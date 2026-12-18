# Changelog

To upgrade, follow the [upgrade guide](https://github.com/zusam/zusam/blob/master/documentation/update.md).

## [0.6.2] - 2026-12-18

### Log
* Fix user profile data leak across groups; restrict email to /me and require a shared group to read another user (@nrobinaubertin)
* Restrict access to a notification to its owner (@nrobinaubertin)
* Block link previews of local and private network addresses, and require login for `/api/links/by_url`. Public posts now load their embeds by link id (@nrobinaubertin)
* Prevent the discovery of valid usernames through the response time of the login (@Neriderc)
* #262 Read all application configuration from `data/config` and add the `zusam:config:show` command (@nrobinaubertin)
* #277 Support rootless podman in the Makefile (@nrobinaubertin)
* #249 Add a Playwright test suite and fix a number of minor issues (@Neriderc)
* #248 Cancel the pending embed fetch of a sent message (@nrobinaubertin)
* #247 Clear input elements after use (@nrobinaubertin)
* #236 Show more specific error messages on the login page (@Neriderc)
* #226 Improve the emoji picker for message reactions (@Neriderc)
* #220 Add `MAILER_FROM` to set the sender address of emails (@Neriderc)
* #218 Add `ALLOW_CREATE_GROUP` to disable group creation, and the `zusam:group:create` command (@Neriderc)
* #217 Ask for confirmation before destructive actions (@Neriderc)
* #204 Build emails with the MJML framework (@Neriderc)
* #219 Fix notifications of deleted messages (@Neriderc)
* #214 Fix the API key reset loop, and the bookmark page for users without bookmarks (@Neriderc)
* #205 Fix the settings page not updating on save, and JSON in notifications for messages without a title (@Neriderc)

### Remarks

Security, feature and bugfix release.  
This update has no database structure change.  
The container no longer copies environment variables such as `ALLOW_EMAIL`, `DOMAIN`, `LANG` or `MAILER_DSN` into `data/config` at first start. Set these values in `data/config`. Existing `data/config` files keep working. See the [Docker documentation](documentation/docker.md#configuration).

## [0.6.1] - 2026-03-01

### Log
* #176 Add Quill editor to enable rich text content (@Neriderc)
* #170 Add option to pin a message (@Neriderc)
* #188 Add default_notifications environment variable (@Neriderc)
* #177 Add environment variable to set default page (@Neriderc)
* #159 Add error when public link token is invalid (@Neriderc)
* #123 Rework Makefile, add integration tests, add loading placeholder for messages (@nrobinaubertin)
* #199 Fix embeds (@nrobinaubertin)
* #187 Fix search issue (@Neriderc)
* #182 Change pin icon display location and color (@nrobinaubertin)
* #158 Various improvements (@nrobinaubertin)

### Remarks

Feature and bugfix release.

## [0.6.0] - 2026-01-19

### Log
* #116 Various improvements (@nrobinaubertin)
* #115 Performance improvements (@nrobinaubertin)
* #114 Fixes (@nrobinaubertin)
* #111 Update dependencies (@nrobinaubertin)
* #110 Fix migrations (@nrobinaubertin)
* #109 Regroup all translation files in one place (@nrobinaubertin)
* #108 Add API tests and various minor changes picked up from tests (@Neriderc)
* #107 Add $sortOrder to Message (@Neriderc)
* #106 Fix issue showing user who left group (@Neriderc)
* #105 Fix group name in notifications (@Neriderc)
* #104 Email enhancements (@Neriderc)
* #102 Refactor invites to use a separate invite key (@Neriderc)
* #101 Fix container issues after 3.21 update (@nrobinaubertin)
* #99 Html email templates (@Neriderc)
* #98 Update container (@nrobinaubertin)
* #95 Add message reaction functionality (@Neriderc)
* #94 Fix errors when user deleted (@Neriderc)
* #93 Refactor email sending (@Neriderc)
* #92 Add feed functionality (@Neriderc)
* #91 Fix English (@Neriderc)
* #88 Fix create group (@Neriderc)
* #82 Retrieve default language from API (@Neriderc)
* #78 Add config option to disable public links (@Neriderc)

### Remarks

Feature release.  
This update has a database structure change. Please see the corresponding migration file.  
The data migration procedure was changed for this update. Don't forget to backup your data before applying it.

## [0.5.6] - 2024-10-31

### Log
- Add CONTRIBUTING.md and SECURITY.md (@Neriderc)
- Fix a rare issue with the convertImage command (@nrobinaubertin)
- Add PROTOCOL and PORT to the backend configuration (@Neriderc)
- Update translations (thank you to all the translators)
- Add config option to show or hide the invite link for groups (@Neriderc)
- Modernize and simplify access control (@nrobinaubertin)
- Fix XSS security issue (Thanks @ppfeister for reporting it)

### Remarks

I want to particularly thank @Neriderc for his hard work on this release.

## [0.5.5] - 2023-11-23

### Log
- Update documentation
- Pin preact to 10.17.1 to fix wrong order of messages
- Rename the '*' serialization group to 'public'
- Fix group creation
- Add a basic CI on github
- Remove support for php 8.0
- Rework & fix the objectNormalizer
- Various fixes, updates and linting

### Remarks

Mostly bugfix release.

## [0.5.4] - 2023-09-19

### Log
- Reworked translation files names
- Added Korean, Hungarian, German, Tamazight and Chinese translations
- Fix SUBPATH feature
- Correctly handle ctrl+clic on notifications
- Rework container to be rootless
- Add default miniature image when the main errors out
- Use Symfony's cache to all things related to groups
- Remove caching from nginx to simplify and only rely on the browser
- Add some safeguards to loading messages
- Fix avatars when using dark reader
- Fix message preview generation
- Fix some cases of undefined variables
- Fix some youtube search links embeds
- Improve speed of group GetPage controller
- Improve speed of some API endpoints
- Improve the "requires javascript" message
- Remove FrameworkExtraBundle
- Remove insta embed; fix bandcamp embed

### Remarks

Mostly bugfix release.

## [0.5.3] - 2022-10-02

### Log

- Update French translation from [Weblate](https://hosted.weblate.org/projects/zusam/core/)
- Rework notifications to mark them as read instead of removing them
- Don't remove notifications older than 1 year anymore
- Add easter egg to go to a random message within a group: /groups/:id/random
- Display loading animation for files
- Remove service workers
- Fix bookmark handling
- Fix a lot of glightbox display issues
- Fix drag'n drop polyfill activating outside of writer
- Fix marking notifications as read
- Fix multi-queues file upload
- Fix embed for some youtube URLs
- Fix refresh of user-settings component

### Remarks

Mostly bugfix release.

## [0.5.2] - 2022-09-12

### Log

- Make files reordering possible via drag'n drop
- Add dutch to the webapp languages (thanks [Matthias](https://github.com/matthiaz))
- Update container to alpine 3.16
- Add some dev scripts
- Replace nlg by glightbox
- Add a route only for login throttling
- Replace yarn by npm for the webapp
- Rework container image creation process

### Remarks

Minor feature release.

## [0.5.1] - 2022-07-16

### Log

- Disable submit button if upload is in progress
- Add parameters to the configuration file
- Throttle login attempts (vulnerability issue found by [Mephue](https://twitter.com/mephue))
- Add a lot of configuration parameters (check to [.env file](https://github.com/zusam/zusam/blob/master/api/.env))
- Switch default .env to "prod" instead of "dev"

### Remarks

Mostly bugfix release.

## [0.5] - 2022-04-24

### Log

- Allow pasting image file from clipboard
- Add a 'read' attribute to notifications (not used for now)
- Add PrepareNotifications command
- Add Tag entity (not used for now)
- Add a 'type' attribute to message entities (not used for now)
- Add bookmark entity
- Add breadcrumbs navigation when displaying messages
- Add loading background animation for messages
- Use i18next for the translation
- Use react router v6 as routing system
- Better embed instagram posts
- Correctly embed application/ogg links
- Embed invidious links
- Fix lichess blog urls embed
- Fix links not being recognized as sometimes ending with a dot
- Fix youtube shorts embeds
- Limit notification list to 20 items
- Remove RepairDatabase command
- Remove image in-browser reduction
- Upgrade container to alpine 3.15
- Upgrade to Symfony 6
- Upgrade to bootstrap 5.1
- Upgrade to parcel v2
- Upgrade to yarn berry

### Remarks

Feature release.  
This update has a database structure change. Please see the corresponding migration file.  
The data migration procedure was changed for this update. Don't forget to backup your data before applying it.

## [0.4.5] - 2021-06-25

### Log

- Add bot feature
- Add UserStatistics command
- Add GroupStatistics command
- Add StorageStatistics command
- Add spinner during search
- Add warning when javascript is disabled
- Allow messages to disable embeds with the `no_embed` key
- Don't generate preview based on URLs on message creation
- Limit number of notifications on the frontend to 100
- Use alpine's composer in the container build
- Fix api info 'allow_email' not being boolean
- Fix nlg not hidding on navigation
- Fix subpath issues on create-group

### Remarks

Minor feature release.  

## [0.4.4] - 2021-03-03

### Log

- Add pdf upload support
- Replace the "view original" button by a download button in the media view
- Add confirmation effect on bookmark addition/removal
- Fix a lot of possible crashes with the search
- Fix twitch embeds
- Fix ctrl+enter not working on multiple browsers (to send current message)
- Fix issues when installing on a subpath

### Remarks

Minor feature release.  

## [0.4.3] - 2021-01-17

### Log

- Fix lichess embeds
- Avoid multiple calls to the endpoint for the same search
- Fix public link not taking subpath into account
- Use user submitted createdAt on message creation
- Change display of video being converted
- Change icon for the backButton
- Display notification title on hover
- Remove hover effect on avatars
- Increase XL layout threshold
- Fix bookmark board when some messages are missing
- Rework options of PreparePreviews command
- Update API dependencies (fix youtube embeds)

### Remarks

Minor fix release.  
You can fix the existing youtube embeds (if some are missing)
with the PreparePreviews command.  

```shell
php bin/console zusam:prepare-previews --force --filter=youtube.com
php bin/console zusam:prepare-previews --force --filter=youtu.be
```

## [0.4.2] - 2020-09-06

### Log

- Add auto-generated API documentation at /api/doc
- The webapp now correctly handles api upload capabilities
- Enable reset of the user's own API key
- Use the Symfony UUID polyfill
- Embed arte.tv
- Add a new feature: bookmarks
- Rework file upload inner working to make them more reliable
- Enhance notifications display
- Various fixes

### Remarks

Minor feature release.  
This release fixes support for emails login with a '+' in them. If you have user like that, they will not be able to log in anymore.  
You can fix this by running the following on the database:

```sql
UPDATE user SET login = replace(login, ' ', '+');
```

## [0.4.1] - 2020-04-21

### Log

- Rework the cache by offloading it to service workers.
- Add ALLOW_* parameters to the API to only allow certain types of uploads
- Embed lichess.org
- Decorelate cache and long term storage
- Use bootstrap as the base for the scss (again)
- Add purgeCSS to remove unused compiled css
- Display group names in messages
- Rework message component (code simplifications)
- Remove href for images while in edit mode (clicking on it would quit editing)
- Various tiny fixes

### Remarks

Mostly bugfix release.

## [0.4] - 2020-02-16

### Log

- Rework backend to remove dependency to api-platform
- Rework container to be compatible with podman
- Start writing tests and prepare test environment
- Store log outside of the database in a plain file
- Upgrade to Preact 10
- Upgrade to Symfony 5
- Split out some modules from the webapp
- Add notifications feature
- Add reply to comments feature
- Add search feature
- Fix loadEnv issues on the backend
- Add IDLE_HOURS parameter for the backend
- Fix Uuid service from producing invalid UUIDs
- Allow Zusam to be on a subpath of the domain
- Fix notification emails
- Add CSP headers to the container
- Rework the container to be "podman compatible"
- Create identicons for users without an avatar
- Use prettier on the webapp

### Remarks

Feature release.  
This update has a database structure change.
Please see the corresponding migration file.  

## [0.3.2] - 2019-08-24

### Log

- Add installation guide for debian buster with apache
- Add some necessary directories to git: data/cache and data/files
- Fix dev scripts when used in a git worktree directory
- Take timing from twitch url into account in embeds
- Use fixed height images in the lightbox (nlg.js)

### Remarks

Bugfix release.

## [0.3.1] - 2019-08-01

### Log

- Add documentation for debian buster
- Add user list in group-settings
- Allow long format images
- Display share button only if the user has more than 1 group
- Fix avatar change and upscale its resolution
- Fix english translation
- Fix new messages not appearing immediately
- Fix signup during invitation
- Fix title input changing form when inputting a space
- Remove demo instance files
- Update dependencies and dockerfile packages

### Remarks

Mostly bugfix release.

## [0.3] - 2019-07-24

### Log

- Update to symfony 4.3
- Switch security password encoder to 'auto'
- Regenerate message preview on edition
- Add "default group" option
- Add Log and System entities
- Add CleanLogs, CleanGroups, CleanMessages, RepairDatabase commands
- Add message sharing feature
- Rework Cron: will now be called on kernel.terminate event
- Redirect nginx output to stdout
- Return only JSON from the API
- Avoid displaying empty messages
- Simplify commands invocations
- .env is now the default config and .env.local symlinks to data/config

### Remarks

Feature release.  
This update has a database structure change.
Please see the corresponding migration file.  

Cron tasks will now execute after each API call. This means that if your Zusam instance is visited sufficiently often, you don't need to call it from the system cron anymore.  
The first time RepairDatabase will be executed, it could take some time (and cause some API calls to timeout). To avoid this, you can execute it yourself during the upgrade (after having applied the SQL migration) with `php api/bin/console zusam:repair-database`.

:warning: The configuration change (.env => .env.local) could impact you if you customized your configuration file paths. Make sure to update the symlink if necessary.  
These changes were made to be compliant with the symfony specifications:
- https://symfony.com/doc/current/best_practices/configuration.html
- https://symfony.com/doc/current/configuration/dot-env-changes.html

## [0.2] - 2019-05-06

### Log

- Add slovak translation
- Add opt-in notification emails
- Fix video loading in albums
- Add public link feature
- Rework news styling
- Fix gif upload
- Declare the webapp as a PWA with a share-intent

### Remarks

Feature release.  
:warning: Support for PHP 7.1 was dropped.  
This update has a database structure change.
Please see the corresponding migration file.  

## [0.1.1] - 2019-03-29

### Log

- Fix styling issues in chrome
- Fix s6 lockups in docker
- Fix lightbox on image urls
- Add a writerId to each writer component to avoid edge cases
- Add spanish translation

### Remarks

Mostly bugfix release.

## [0.1] - 2019-03-21

This is the first release of Zusam that is meant to be used broadly.
