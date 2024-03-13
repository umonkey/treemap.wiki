Trees:

- `GET /v1/trees` -- list trees.
- `GET /v1/trees/{id}` -- get a single tree details.

## List trees

Example request:

``` HTTP
GET /v1/trees HTTP/1.0
```

Example response:

``` json
{
  "trees": [
    {
      "id": 1,
      "lat": 37.7749,
      "lon": -122.4194
    },
    {
      "id": 2,
      "lat": 37.7749,
      "lon": -122.4194
    },
    {
      "id": 3,
      "lat": 37.7749,
      "lon": -122.4194
    }
  ]
}
```