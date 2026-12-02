# Q3 — GitHub and JSONPlaceholder APIs

## Retrieved data

- GitHub profile: [`github_profile.json`](github_profile.json), retrieved with `curl` from `https://api.github.com/users/Vivek-18-10`.
- JSONPlaceholder posts: [`sample_posts.json`](sample_posts.json), retrieved with `curl` from `https://jsonplaceholder.typicode.com/posts`.
- The saved profile identifies the account as `Vivek-18-10`, with 10 public repositories, 0 followers, and an account creation timestamp of `2026-06-03T13:08:39Z`.
- The saved posts response contains 100 posts.

These values describe the responses retrieved for this assignment and may change if the API is queried again.

## `jq` examples

From the repository root, extract the requested profile fields:

```bash
jq '{name, public_repos, followers, created_at}' API/github_profile.json
```

Count the posts in the saved JSON array:

```bash
jq 'length' API/sample_posts.json
```

`{name, public_repos, followers, created_at}` is a jq object constructor. Each key looks up the field with the same name in the input JSON. `length` returns the number of elements in the posts array.

## REST and HTTP status codes

A REST API exposes resources through HTTP URLs and standard HTTP methods. A client such as `curl` sends a request; the server responds with a status code and often a JSON representation of the requested resource.

- **200 OK** means the request succeeded. The response body contains the requested data when the endpoint provides it.
- **404 Not Found** means the server could not find the requested resource at that URL.

The JSON files in this folder are the API response bodies, rather than hand-written examples.
