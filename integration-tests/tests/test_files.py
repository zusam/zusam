"""Integration tests for file operations."""

from pathlib import Path

import httpxyz
import pytest

from conftest import run_console

MEDIA_DIR = Path(__file__).parent.parent

# One upload per tool that the API calls to read a file:
# ImageMagick for images, Ghostscript for PDF documents, ffmpeg for videos.
MEDIA_FILES = [
    pytest.param("icon-512x512.png", "image/png", id="image"),
    pytest.param("test.pdf", "application/pdf", id="pdf"),
    pytest.param("test.mov", "video/quicktime", id="video"),
]

# The sizes that the webapp asks for: a video poster, and a message preview.
MINIATURES = [
    pytest.param("thumbnail/1280/720", id="thumbnail"),
    pytest.param("crop/320/180", id="crop"),
]

JPEG_MAGIC = b"\xff\xd8\xff"


def upload(client: httpxyz.Client, name: str, mime_type: str) -> dict:
    """Upload a file from the integration-tests directory and return its metadata."""
    files = {"file": (name, (MEDIA_DIR / name).read_bytes(), mime_type)}
    response = client.post("/api/files", files=files)
    assert response.status_code == 201, response.text
    return response.json()


def test_upload_image(auth_client: httpxyz.Client, test_image_bytes: bytes):
    """
    Test uploading an image file.

    This test demonstrates:
    1. Uploading a file via multipart/form-data
    2. Verifying the response contains file metadata
    """
    files = {"file": ("test.png", test_image_bytes, "image/png")}

    response = auth_client.post("/api/files", files=files)

    assert response.status_code == 201
    file_data = response.json()

    # Verify response contains expected fields
    assert "id" in file_data
    assert "contentUrl" in file_data
    assert "type" in file_data
    assert file_data["type"] == "image/png"


@pytest.mark.parametrize("miniature", MINIATURES)
@pytest.mark.parametrize(("name", "mime_type"), MEDIA_FILES)
def test_miniature(auth_client: httpxyz.Client, name: str, mime_type: str, miniature: str):
    """The API makes a JPEG miniature of each supported media type."""
    file_data = upload(auth_client, name, mime_type)
    assert file_data["type"] == mime_type

    response = auth_client.get(f"/api/images/{miniature}/{file_data['id']}")

    assert response.status_code == 200, response.text
    assert response.headers["content-type"] == "image/jpeg"
    assert response.content.startswith(JPEG_MAGIC)


def test_convert_video(auth_client: httpxyz.Client, default_group_id: str):
    """
    zusam:convert:video converts a raw video to mp4 with ffmpeg.

    The API keeps a small mp4 as it is, so the test uploads a QuickTime video.
    The command only converts a video that a message uses.
    """
    file_data = upload(auth_client, "test.mov", "video/quicktime")
    assert file_data["status"] == "raw"
    message = {"group": default_group_id, "data": {"text": "video"}, "files": [file_data["id"]]}
    assert auth_client.post("/api/messages", json=message).status_code == 201

    result = run_console("zusam:convert:video")
    assert result.returncode == 0, f"stdout: {result.stdout}\nstderr: {result.stderr}"

    converted = auth_client.get(f"/api/files/{file_data['id']}").json()
    assert converted["status"] == "ready"
    assert converted["type"] == "video/mp4"
    assert converted["contentUrl"] == f"{file_data['id']}.mp4"
    video = auth_client.get(f"/files/{converted['contentUrl']}")
    assert video.status_code == 200
    # An mp4 file starts with a box of type "ftyp" after the 4 bytes of the box size.
    assert video.content[4:8] == b"ftyp"
