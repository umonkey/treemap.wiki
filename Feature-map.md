**Table of Contents:**

- [Features](#features)
- [Development](#development)


## Features

- [x] Browse the map of trees.
  - [x] Use the geolocation API to find where you are.
  - [x] Remember map center and zoom between sessions.
  - [x] [[Search for trees|Searching for trees]] by name or genus.
  - [x] Search for trees by state: healthy, sick, deformed.
  - [x] Marker colors depend on tree state (healthy, sick).
  - [x] Use clustering to speed up display.
  - [x] Use a [[vector map|Base layers]] for higher quality and zoom.
  - [x] Display a photo in the map popups.
  - [x] Display tree state and update date in the popup.
  - [x] Disable clustering after some zoom level (20+).
  - [ ] Find a base layer in English.
- [x] Get details for a tree.
  - [x] Display basic tree info, location.
  - [x] Share tree details.
  - [x] Quick indication of tree status using colors.
  - [x] Display when tree info was updated.
  - [x] Display all photos uploaded for a tree.
  - [x] Display tree id.
  - [x] Link from tree details to OSM, Wikidata.
  - [ ] Subscribe to changes for a tree.
  - [ ] Display who added the tree.
  - [ ] Add full-screen map expander button.
- [x] Add a new tree to the map.
  - [x] Pick tree coordinates.
  - [x] Add basic tree info: name, height, circumference, canopy, state.
  - [x] Add photos.
  - [x] Add tree genus / species.
  - [ ] Add a howto page for genus / species.
  - [ ] Adopt an existing [[database of tree species|Species database]].
  - [x] Suggest recently used species.
- [x] Edit an existing tree.
  - [x] Update tree name, height, circumference, canopy, state.
  - [x] Change (correct) tree location.
  - [x] Add photos.
  - [x] Add comments.
    - [x] Display comment author and userpic.
- [ ] Community features.
  - [x] Authenticate using Google, Android-friendly.
  - [x] Share a tree.
    - [ ] Generate preview images for sharing (og:image).
  - [x] Describe [[mapping best practices]].
  - [ ] Authenticate using Apple, iPhone-friendly.
  - [ ] Add moderation for images.
- [ ] Monitoring
  - [x] Find trees that have basic metrics missing.
  - [x] Find trees that have no photos.
  - [ ] Find trees that were updated more than N months ago.
- [ ] [[OSM Integration]]
  - [x] Pull trees from OSM.
  - [ ] Pull tree changes from OSM.
  - [ ] Push changes to OSM.

Other features:

- [[Tree mapper mode]], for quicker adding of new trees.
- [[Tree replacement]], for tracking history of a tree place.


## Development

- [x] Use a queue like SQS for off-loading slow tasks like image resizing.
- [x] Research if [DynamoDB](https://github.com/umonkey/treemap/wiki#database) can be used for [[geo-spatial data|Geospatial queries in DynamoDB]].
- [x] Set up Docker image publishing via GitHub Actions.
- [ ] Rate limit updates.
- [ ] Rate limit file uploads.
- [x] Optionally [[use S3 as file storage|HOWTO Store files in S3]].
- [x] Add local zero-config file upload backend for testing.
- [ ] Add some load testing scripts.
