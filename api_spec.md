# API Specification

## Base URL

https://jsonplaceholder.typicode.com

## Resource

/posts

## Test 1: Get post by ID

### Endpoint

GET /posts/1

### Expected Response

Status code:

200

The response must be a JSON object.

Expected fields:

- userId
- id
- title
- body

Expected values:

- id must be 1

Expected data types:

- userId: integer
- id: integer
- title: string
- body: string

---

## Test 2: Filter posts by userId

### Endpoint

GET /posts?userId=1

### Expected Response

Status code:

200

The response must be a JSON array.

Requirements:

- the response must contain at least one item;
- every item must contain the field `userId`;
- every returned item must have `userId` equal to 1.

---

## Test 3: Create a post

### Endpoint

POST /posts

### Request Headers

Content-Type: application/json

### Request Body

Example:

```json
{
  "title": "QA test post",
  "body": "Generated API test",
  "userId": 1
}

Expected Response

Status code:

201

The response must be a JSON object.

The response must contain:

title
body
userId
id

Expected values:

title must match the request;
body must match the request;
userId must match the request.

Expected data types:

title: string
body: string
userId: integer
id: integer
Important Note

JSONPlaceholder simulates write operations.

The POST request returns a successful response and a generated ID, but the created resource is not permanently stored on the server.

Test Cases to Generate

Generate exactly 3 tests:

Positive GET test for /posts/1.
Functional filtering test for /posts?userId=1.
Positive POST test for /posts.