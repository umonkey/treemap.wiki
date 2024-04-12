This is a simple task tracker.


## Frontend

- [x] Use geolocation API to center.
- [x] Add the "add tree" button.
- [x] Add the "add tree" dialog.
  - [x] Add a side pane for desktop.
  - [x] Add a bottom pane for mobile.
  - [x] Use crosshair style pointing when adding trees.
  - [ ] Upload tree photos.
  - [ ] Add species name.
  - [ ] Add tree status.
- [ ] Add tree species database.
- [ ] Add comments to trees.
- [x] Add the edit tree UI.
- [x] Add [vector tiles](https://docs.mapbox.com/api/maps/vector-tiles/) for infinite zoom.
- [ ] Find a map layer in English.
- [x] Add Storybook to test components. [#13](https://github.com/umonkey/treemap/pull/13)
- [x] Remove zoom buttons from mobile UI.
- [x] Log in using Google.
- [ ] Log in using Apple.
- [ ] Pull trees from OSM.
- [ ] Push trees to OSM.
- [x] Add a page on [[mapping best practices]].


## Backend

- [ ] Create a queue for delayed request processing.
- [ ] Receive the tree data from the frontend and send to a queue.
- [x] Add new tree props to table `trees_props`.
- [x] Research if [DynamoDB](https://github.com/umonkey/treemap/wiki#database) can be used for [[geo-spatial data|Geospatial queries in DynamoDB]].
- [x] Authenticate requests.

## Other

- [x] Set up Docker image publishing via GitHub Actions.