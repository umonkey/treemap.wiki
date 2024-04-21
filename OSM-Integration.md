This page collects findings on how to integrate with OSM.

To integrate with OSM, we need to download all trees to the local database, and send updates back to OSM whenever we have them.


## OSM basics

In OSM, single trees are nodes with the following tags of our interest:

- [natural=tree tag](https://wiki.openstreetmap.org/wiki/Tag:natural%3Dtree), defines a single tree.
- [lef_type](https://wiki.openstreetmap.org/wiki/Key:leaf_type), can be mapped from species.
- [genus](https://wiki.openstreetmap.org/wiki/Key:genus), holds the first part of the latin scientific name, like *Quercus* or *Fraxinus*.  There are also localized versions like [genus:en](https://wiki.openstreetmap.org/wiki/Key:genus:en).


## Some tools

- To get information on a node by its id, a link [like this](https://www.openstreetmap.org/node/11638197594) can be used.