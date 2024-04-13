**Table of Contents:**

- [Add a tree](#add-a-tree)
- [Get tree details](#get-tree-details)
- [List trees](#list-trees)


## Add a tree

Example request:

``` HTTP
POST /v1/trees HTTP/1.0
Authorization: Bearer ..token..

{
  "lat": 1.2,
  "lon": 3.4,
  "name": "Big Oak",
  "height": 25.0,
  "circumference": "3.72",
  "diameter": "15",
  "state": "healthy",
}
```

Example response:

``` HTTP
202 OK HTTP/1.1
```


## Get tree details

Example request:

``` HTTP
GET /v1/trees/123 HTTP/1.0
```

Example response:

``` http
200 OK HTTP/1.0
Content-Type: application/json

{
  "lat": 1.2,
  "lon": 3.4,
  "name": "Big Oak",
  "height": 25.0,
  "circumference": "3.72",
  "diameter": "15",
  "state": "healthy",
}
```


## List trees

Example request:

``` HTTP
GET /v1/trees HTTP/1.0
```

Example response:

``` http
200 OK HTTP/1.1
Content-Type: application/json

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