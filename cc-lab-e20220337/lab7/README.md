# Cloud Lab 7 Submission — API Gateway and DynamoDB

- **Student name:** DOEUNG SREYPY
- **Student ID:** e20220337
- **Learner Lab user name:** voclabs/user5619314=DOEUNG_SREYPY
- **Date completed:** December 12, 2026

---

## Screenshots

### 1. DynamoDB table
![DynamoDB table](images/01-dynamodb-table.png)

### 2. Table items
![Table items](images/02-dynamodb-items.png)

### 3. REST API resources
![REST API resources](images/03-api-resources.png)

### 4. GET mapping template
![GET mapping template](images/04-get-mapping-template.png)

### 5. POST /fruit
![POST /fruit](images/05-post-request.png)

### 6. GET /fruit/{name}
![GET /fruit/{name}](images/06-get-request.png)

### 7. Stage and Invoke URL
![Stage and Invoke URL](images/07-stage.png)

---

## Scripts

- [`populate_table.py`](populate_table.py)
- [`get_fruit.py`](get_fruit.py)
- [`add_fruit.py`](add_fruit.py)

---

## Questions

1. **Apple / Red and Apple / Green are two separate items. Why does DynamoDB accept two items with the same Name?**
   The `Fruits` table uses a **composite primary key** consisting of `Name` (partition key) and `Color` (sort key). In DynamoDB, every item is uniquely identified by the combination of both keys together (`Name` + `Color`). Because `("Apple", "Red")` and `("Apple", "Green")` have different sort keys, their composite primary keys are distinct, allowing both items to coexist in the same partition.

2. **Your API's GET method sends a POST request to DynamoDB. Explain why.**
   Although the client sends a RESTful `GET` request to API Gateway, the underlying AWS DynamoDB Service API is an RPC-style HTTP API where all actions—including read operations like `GetItem`—are invoked via HTTP `POST` requests with a JSON request body specifying the action target (`DynamoDB_20120810.GetItem`) and key payload. API Gateway bridges the two styles by accepting an incoming `GET` and translating it into an outbound `POST` to DynamoDB.

3. **What does a mapping template do? Use your GET template as the example: where does each value come from?**
   A Velocity Template Language (VTL) mapping template transforms the incoming client request parameters and payload into the exact JSON structure required by the backend AWS service (DynamoDB `GetItem`). In the `GET /fruit/{name}` mapping template:
   - `"TableName": "Fruits"` is hardcoded directly inside the template body.
   - `"Name": { "S": "$input.params('name')" }` extracts the `{name}` **URL path parameter** from the request path (e.g., `Apple` from `/fruit/Apple`).
   - `"Color": { "S": "$input.params('color')" }` extracts the `color` **URL query string parameter** from the request URL (e.g., `Red` from `?color=Red`).

4. **What happened when you called GET /fruit/Apple without the color parameter? Why?**
   Calling `GET /fruit/Apple` without `?color=...` causes DynamoDB to return an error (or empty/validation failure, e.g., `ValidationException: The provided key element does not match the schema`) because `Color` is part of the table's composite primary key, and `GetItem` requires both the partition key (`Name`) and sort key (`Color`) to locate an exact item. (If request validation is enabled on the Method Request where `color` is marked **Required**, API Gateway immediately rejects the request with a `400 Bad Request` `"Missing required request parameters: [color]"` before calling DynamoDB.)

5. **This API has no server and no Lambda function. Name one advantage and one limit of integrating API Gateway directly with DynamoDB.**
   - **Advantage:** Lower latency, lower cost, and zero compute management—there is no Lambda cold start, no server maintenance, and no extra compute billing layer between API Gateway and DynamoDB.
   - **Limit:** Complex business logic, multi-step database transactions, custom authentication/authorization rules, or external API calls cannot be implemented cleanly in VTL mapping templates, making VTL hard to debug and maintain for non-trivial workflows.

---

## Problems and how I solved them (optional)

- Running `pip3 install --user requests` in AWS CloudShell failed because CloudShell uses a virtual environment where `--user` installs are disabled, and running `get_fruit.py` initially raised a `MissingSchema` error because the placeholder URL had not been replaced yet. Checking the Python traceback confirmed `requests` was already pre-installed in the CloudShell environment, and replacing `YOUR_INVOKE_URL` with the deployed stage `v1` Invoke URL resolved the request error.

---


## Clean up

- [x] `FruitsAPI` deleted.
- [x] `Fruits` table deleted.