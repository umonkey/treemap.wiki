This page collects findings on how to integrate with OSM.
We currently publish our data as user [YerevanTreeMaps](https://www.openstreetmap.org/user/YerevanTreeMap).

**Table of Contents:**

- [Current status](#current-status)
- [OSM basics](#osm-basics)
- [Integration plan](#integration-plan)
- [Pulling data from OSM](#pulling-data-from-osm)
- [Pushing data to OSM](#pushing-data-to-osm)
- [Some tools](#some-tools)


## Current status

- [x] Import new trees from OSM.
- [ ] Import tree updates from OSM.
- [x] Export new trees to OSM.
- [ ] Export changes to OSM.


## OSM basics

In OSM, single trees are nodes with the following tags of our interest:

- [natural=tree tag](https://wiki.openstreetmap.org/wiki/Tag:natural%3Dtree), defines a single tree.
- [leaf_type](https://wiki.openstreetmap.org/wiki/Key:leaf_type), can be mapped from species.
- [genus](https://wiki.openstreetmap.org/wiki/Key:genus), holds the first part of the latin scientific name, like *Quercus* or *Fraxinus*.  There are also localized versions like [genus:en](https://wiki.openstreetmap.org/wiki/Key:genus:en).
- [species](https://wiki.openstreetmap.org/wiki/Key:species) is the full latin name, like *Quercus robur* or *Tilia cordata*.  If this is set, then `genus` is not needed.
- [species:wikidata](https://wiki.openstreetmap.org/wiki/Key:species:wikidata) which is a code like *Q158746* which has a detailed information on the [wikidata site](https://www.wikidata.org/wiki/Q158746), including names in many different languages, photos.  Would be great to use this in our species suggestions.


## Integration plan

1. Add the [[osm_trees table]] to contain information on all trees found during last import.  The table should contain all data that we use, like: genus, height, circumference, etc.  Use this table to create diffs when sending updates.
2. Create a script that pulls data from OSM and adds it to the [[osm_trees table]].
3. Add an `osm_id` field to the [[trees table]] to map local trees to OSM.  Assign a value when creating new nodes in OSM.


## Pulling data from OSM

Updates are pulled from OSM using the `treemap osm-pull` command.  That command uses the [Overpass API](https://wiki.openstreetmap.org/wiki/Overpass_API) to pull all `natural=tree` nodes from the configured area and put them with the related tags in the [[osm_trees table]].  Next we see if there are OSM nodes for which we don't have records in our [[trees table]] (matching by the `osm_id` field) and we add them.  That's how we pull new trees from OSM.  This process normally runs every hour.  The update region is defined in the `src/utils/env.rs` file.


## Pushing data to OSM

New trees are pushed to OSM using the `treemap osm-push` command.  We look in the [[trees table]] to find trees that don't have an `osm_id`, create a new changeset and send 100 of those trees to OSM using the API.  We then set the new received `osm_id` in the [[trees table]].  This is how we push new trees to OSM.  This process normally runs every hour.


## Some tools

- To get information on a node by its id, a link [like this](https://www.openstreetmap.org/node/11638197594) can be used.
- [Overpass Turbo](https://overpass-turbo.eu/) can be used to construct queries, run them manually and download filtered data for a bounding box.  There are [issues](https://gis.stackexchange.com/questions/127315/filtering-overpass-api-by-country) with finding data related to a country or a region, so perhaps using a pre-defined bounding box is an ok solution for now.
- The [Overpass API](https://wiki.openstreetmap.org/wiki/Overpass_API) is the official and recommended read-only interface to the OSM data. It should be used to actually execute the queries and get the data we need.