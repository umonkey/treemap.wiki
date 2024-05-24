It is possible and rather easy to create detailed base map layer with consumer grade drones.  The procedure is the following.

## Capture the images

Just fly with your drone over the area that you would like to capture, point the camera down, and take photos.  Best to keep altitude fixed, like 100 or 150 meters above ground.


## Stitch the images

[OpenDroneMap](https://www.opendronemap.org/) is a software that takes a bunch of drone photos and stitches them together to create a single image with combined data.  The easiest way to use it is from the command line, using Docker, as described on [this page](https://www.opendronemap.org/odm/).

TLDR: create a folder named `datasets/project/images`, put your images in that folder, then run the following command:

```
docker run -ti --rm -v $PWD/datasets:/datasets docker.io/opendronemap/odm --project-path /datasets project
```

It will take a short while, then your resulting image will be available in `datasets/project/odm_orthophoto/odm_orthophoto.tif`.


## See also

- [ODM Tutorial](https://docs.opendronemap.org/tutorials/)