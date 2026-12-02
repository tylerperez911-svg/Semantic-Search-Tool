REST APIs

A REST API is an application programming interface that allows software systems to communicate over HTTP. REST stands for Representational State Transfer. REST APIs commonly expose resources through URLs called endpoints.

An API endpoint identifies a particular resource or operation. For example, an API might provide a /users endpoint for retrieving users and a /users/42 endpoint for retrieving a specific user.

HTTP methods describe the operation a client wants to perform. GET is normally used to retrieve information. POST is used to create a new resource. PUT and PATCH can be used to update resources, while DELETE removes a resource.

A GET request to /users might return a list of users. A GET request to /users/42 could return information about the user with an ID of 42. A POST request to /users could include a JSON request body containing the information needed to create a new user.

HTTP status codes communicate the result of a request. A status code of 200 generally indicates a successful request. A 201 status code indicates that a resource was successfully created. A 400 status code indicates a bad request, while 401 and 403 commonly represent authentication or authorization problems. A 404 status code means that a requested resource was not found. A 500 status code indicates a server-side error.

JSON is one of the most common formats used by modern REST APIs. JSON represents information using objects, arrays, strings, numbers, Boolean values, and null values. JSON is easy for both humans and programs to read.

API requests can include headers. Headers provide additional information about a request or response. The Content-Type header can indicate that a request body contains JSON. Authorization headers can contain credentials or tokens used to authenticate a client.

Query parameters allow clients to customize requests. For example, /users?limit=10 might request a maximum of ten users. Query parameters are useful for filtering, sorting, pagination, and searching.

Path parameters identify specific resources. In an endpoint such as /users/{user_id}, the user_id value identifies which user the client wants.

APIs often use pagination when a collection contains a large number of resources. Instead of returning thousands of records in one response, an API can return a smaller page of results and provide information that allows the client to request additional pages.

Authentication determines who a user or application is. Authorization determines what that authenticated user or application is allowed to do. APIs can use API keys, session credentials, OAuth tokens, or JSON Web Tokens.

API documentation describes available endpoints, request formats, response formats, authentication requirements, and possible errors. Tools such as OpenAPI can generate interactive API documentation automatically.

Clients can communicate with APIs using command-line tools such as curl or programming libraries such as Python requests. API testing tools such as Postman can also send requests and display responses.

A well-designed REST API uses predictable resource names, appropriate HTTP methods, meaningful status codes, and consistent response structures. These conventions make APIs easier for other developers to understand and use.