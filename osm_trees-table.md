The **osm_trees table** is used to store data received from OSM using the [Overpass API](https://wiki.openstreetmap.org/wiki/Overpass_API) during last sync, specific to [natural=tree](https://wiki.openstreetmap.org/wiki/Tag:natural%3Dtree).  The data is used to compile diffs when sending updates to OSM.


### Table structure

| Field | Type | Description |
|-------|------|-------------|
| id | unsigned | OSM node id. |
| lat | float | Tree latitude. |
| lon | float | Tree longitude. |
| genus | string? | Genus, if known. |
| species | string? | Species, if known. |
| height | float? | Height in meters, if known. |
| circumference | float? | Trunk circumference at chest level, if known. |
| diameter_crown | float ? | Crown diameter in meters, if known. |