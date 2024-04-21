This page collects findings on how to integrate with OSM.

To integrate with OSM, we need to download all trees to the local database, and send updates back to OSM whenever we have them.


## OSM basics

In OSM, single trees are nodes with the following tags of our interest:

- [natural=tree tag](https://wiki.openstreetmap.org/wiki/Tag:natural%3Dtree), defines a single tree.
- [lef_type](https://wiki.openstreetmap.org/wiki/Key:leaf_type), can be mapped from species.
- [genus](https://wiki.openstreetmap.org/wiki/Key:genus), holds the first part of the latin scientific name, like *Quercus* or *Fraxinus*.  There are also localized versions like [genus:en](https://wiki.openstreetmap.org/wiki/Key:genus:en).
- [species](https://wiki.openstreetmap.org/wiki/Key:species) is the full latin name, like *Quercus robur* or *Tilia cordata*.  If this is set, then `genus` is not needed.
- [species:wikidata](https://wiki.openstreetmap.org/wiki/Key:species:wikidata) which is a code like *Q158746* which has a detailed information on the [wikidata site](https://www.wikidata.org/wiki/Q158746), including names in many different languages, photos.  Would be great to use this in our species suggestions.


## Integration plan

1. Add an `osm_id` field to the [[trees table]].
2. Add the [[osm_nodes table]] to contain information on all trees found during last import.  Use this table to create diffs when sending updates.
3. Create a script that pulls data from OSM and creates new entries in local database.
  - If species data is missing, use a default value, like *Unknown tree*.


## Some tools

- To get information on a node by its id, a link [like this](https://www.openstreetmap.org/node/11638197594) can be used.
- [Overpass Turbo](https://overpass-turbo.eu/) can be used to construct queries, run them manually and download filtered data for a bounding box.  There are [issues](https://gis.stackexchange.com/questions/127315/filtering-overpass-api-by-country) with finding data related to a country or a region, so perhaps using a pre-defined bounding box is an ok solution for now.
- The [Overpass API](https://wiki.openstreetmap.org/wiki/Overpass_API) is the official and recommended read-only interface to the OSM data. It should be used to actually execute the queries and get the data we need.