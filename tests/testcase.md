| Test ID | Page / Feature                    | Test Scenario                                                                | Test Steps                                                                                                                                                                                                                            | Expected Result                                                                                                                                                                              |
|:--------|:----------------------------------|:-----------------------------------------------------------------------------|:--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| TC-01   | Homepage (Vehicle Search Widget)  | Search for used cars using valid Canadian postal code and make/model filters | 1. Navigate to cargurus.ca.<br>2. Select the Used tab.<br>3. Select Make (e.g., Ford) and Model (e.g., F-150).<br>4. Enter a valid Canadian postal code (e.g., T2P 1J9).<br>5. Click Search.                                          | User is redirected to the Search Results Page (SRP) displaying used Ford F-150 listings sorted by distance/deal rating near the entered postal code.                                         |
| TC-02   | Homepage (Input Validation)       | Attempt vehicle search with an invalid or missing postal code                | 1. On the homepage search widget, leave the postal code blank or enter an invalid format (e.g., 90210 or 12345).<br>2. Click Search.                                                                                                  | Search is blocked, and an inline validation error message ("Enter a valid postcode") is displayed.                                                                                           |
| TC-03   | Homepage (Budget Calculator)      | Calculate estimated buying power and navigate to matching listings           | 1. Scroll to the Estimate your budget section.<br>2. Adjust Est. down payment, Loan term (e.g., 60 months), and Est. monthly payment.<br>3. Toggle Include trade-in.<br>4. Click Shop by budget.                                      | The estimated total vehicle budget updates dynamically in real time, and clicking Shop by budget opens the SRP pre-filtered to cars within that calculated price range.                      |
| TC-04   | Ask Guru / AI Search              | Search for vehicles using natural language prompts                           | 1. Click Ask Guru (or select a prompt under Search in your own words, e.g., "Reliable cars under $35K").<br>2. Enter a custom query (e.g., "AWD SUVs under $30,000 with low mileage") and submit.                                     | The natural language query is parsed into structured search filters (Body Style: SUV, Drivetrain: AWD, Max Price: $30,000) and displays matching inventory.                                  |
| TC-05   | Search Results Page (SRP)         | Apply multi-faceted filters and sort results                                 | 1. From any SRP, apply multiple filters (e.g., Price, Mileage, Transmission, Deal Rating: Great Deal).<br>2. Change the sort dropdown from Best deals first to Lowest price first.                                                    | Listing count updates accurately; all displayed vehicles match the selected criteria and are ordered strictly from lowest to highest price.                                                  |
| TC-06   | Vehicle Details Page (VDP)        | Verify Deal Rating breakdown and submit a dealer lead form                   | 1. Click on any vehicle card from the SRP to open its VDP.<br>2. Inspect the CarGurus Instant Market Value (IMV) / Deal Rating badge.<br>3. Fill out the Check Availability / Contact Dealer form with valid contact info and submit. | VDP displays accurate pricing analysis (e.g., "$X below market"), vehicle history/specs, and submits the inquiry with a confirmation message to the user.                                    |
| TC-07   | Sell My Car / Car Values          | Request an instant valuation / dealer offer for a vehicle                    | 1. Navigate to Sell > Sell my car or Car values.<br>2. Enter a valid VIN or select Year, Make, Model, Trim, and Mileage.<br>3. Complete condition details and submit.                                                                 | System generates an estimated market value range or connects the user with participating local dealer offers.                                                                                |
| TC-08   | Research: Compare Cars            | Side-by-side comparison of two or more vehicles                              | 1. Navigate to Research > Compare cars.<br>2. Select Vehicle A (e.g., 2026 Honda CR-V) and Vehicle B (e.g., 2026 Toyota RAV4).<br>3. Trigger comparison.                                                                              | A side-by-side comparison table loads, accurately contrasting price, fuel economy, dimensions, engine specs, and CarGurus expert ratings.                                                    |
| TC-09   | Research: Expert Reviews & Guides | Browse expert car reviews and filter by make/model                           | 1. Navigate to Research > Reviews (or click a review card such as 2027 Audi Q9 Review).<br>2. Verify page content, image carousel, pros/cons, and score breakdown.<br>3. Click the CTA to shop inventory for that reviewed model.     | Review article loads without broken media, displays the rating out of 10, and links directly to live listings for that exact model.                                                          |
| TC-10   | Localization & Popular Cities     | Switch region/language and browse city-specific popular cars                 | 1. Scroll to Explore popular cars > By city and click a model under Calgary (e.g., Ford F-150).<br>2. Scroll to the footer and toggle the locale selector from Canada (EN) to Canada (FR).                                            | Clicking the city link loads F-150 listings localized to Calgary; toggling to Canada (FR) translates UI navigation, labels, and currency formatting appropriately for French-Canadian users. |

# JSONPlaceholder API Test Cases

**Base URL:** `https://jsonplaceholder.org`  
**Note:** JSONPlaceholder simulates `POST`, `PUT`, `PATCH`, and `DELETE` requests and returns realistic mock responses,
though changes are not permanently persisted on the server.
---

## 1. Positive CRUD Test Cases

### A. Posts (`/posts`)

| Test ID        | Method   | Endpoint   | Test Scenario                                           | Expected Result                                                                         |
|:---------------|:---------|:-----------|:--------------------------------------------------------|:----------------------------------------------------------------------------------------|
| **TC_POST_01** | `GET`    | `/posts`   | Fetch all posts                                         | Status `200 OK`, response is a non-empty JSON array, items match `post_schema.json`.    |
| **TC_POST_02** | `GET`    | `/posts/1` | Fetch single post by valid ID                           | Status `200 OK`, returned `id == 1`, required fields (`title`, `content`, etc.) exist.  |
| **TC_POST_03** | `POST`   | `/posts`   | Create a new post with valid JSON payload               | Status `201 Created` (or `200 OK`), response echoes submitted payload + generated `id`. |
| **TC_POST_04** | `PUT`    | `/posts/1` | Full update of an existing post                         | Status `200 OK`, response reflects all newly updated fields for `id == 1`.              |
| **TC_POST_05** | `PATCH`  | `/posts/1` | Partial update of an existing post (e.g., `title` only) | Status `200 OK`, updated field changes while untouched fields remain intact.            |
| **TC_POST_06** | `DELETE` | `/posts/1` | Delete an existing post by ID                           | Status `200 OK` (or `204 No Content`).                                                  |
| **TC_POST_07** | `HEAD`   | `/posts`   | Retrieve response headers without body                  | Status `200 OK`, `Content-Type` header present, empty response body.                    |

---

### B. Users (`/users`)

| Test ID        | Method   | Endpoint      | Test Scenario                                           | Expected Result                                                                        |
|:---------------|:---------|:--------------|:--------------------------------------------------------|:---------------------------------------------------------------------------------------|
| **TC_USER_01** | `GET`    | `/users`      | Fetch all users                                         | Status `200 OK`, response is a non-empty JSON array, items match `user_schema.json`.   |
| **TC_USER_02** | `GET`    | `/users/1`    | Fetch single user by valid path ID                      | Status `200 OK`, returned `id == 1`, required user fields exist and match types.       |
| **TC_USER_03** | `GET`    | `/users?id=1` | Search/filter user by query parameter `id`              | Status `200 OK`, returned record(s) match `id == 1`.                                   |
| **TC_USER_04** | `POST`   | `/users`      | Create a new user with valid JSON payload               | Status `201 Created` (or `200 OK`), response echoes submitted fields + generated `id`. |
| **TC_USER_05** | `PUT`    | `/users/1`    | Full update of an existing user                         | Status `200 OK`, response reflects all updated user details.                           |
| **TC_USER_06** | `PATCH`  | `/users/1`    | Partial update of an existing user (e.g., `email` only) | Status `200 OK`, `email` is updated while other user fields remain unchanged.          |
| **TC_USER_07** | `DELETE` | `/users/1`    | Delete an existing user by ID                           | Status `200 OK` (or `204 No Content`).                                                 |

---

### C. Comments (`/comments`)

| Test ID        | Method   | Endpoint         | Test Scenario                                                     | Expected Result                                                                         |
|:---------------|:---------|:-----------------|:------------------------------------------------------------------|:----------------------------------------------------------------------------------------|
| **TC_COMM_01** | `GET`    | `/comments`      | Fetch all comments                                                | Status `200 OK`, response is a non-empty JSON array, items match `comment_schema.json`. |
| **TC_COMM_02** | `GET`    | `/comments/1`    | Fetch single comment by valid path ID                             | Status `200 OK`, returned `id == 1`, required comment fields exist.                     |
| **TC_COMM_03** | `GET`    | `/comments?id=1` | Search/filter comment by query parameter `id`                     | Status `200 OK`, returned record(s) match `id == 1`.                                    |
| **TC_COMM_04** | `POST`   | `/comments`      | Create a new comment with valid JSON payload                      | Status `201 Created` (or `200 OK`), response echoes submitted fields + generated `id`.  |
| **TC_COMM_05** | `PUT`    | `/comments/1`    | Full update of an existing comment                                | Status `200 OK`, response reflects all updated comment fields.                          |
| **TC_COMM_06** | `PATCH`  | `/comments/1`    | Partial update of an existing comment (e.g., `comment` body only) | Status `200 OK`, updated field changes while remaining fields stay intact.              |
| **TC_COMM_07** | `DELETE` | `/comments/1`    | Delete an existing comment by ID                                  | Status `200 OK` (or `204 No Content`).                                                  |

---

## 2. Negative & Edge-Case Test Cases

| Test ID       | Method   | Endpoint        | Test Scenario                                       | Expected Result                                                  |
|:--------------|:---------|:----------------|:----------------------------------------------------|:-----------------------------------------------------------------|
| **TC_NEG_01** | `GET`    | `/posts/999999` | Fetch resource with non-existent ID                 | Status `404 Not Found`.                                          |
| **TC_NEG_02** | `DELETE` | `/users/999999` | Delete resource with non-existent ID                | Status `404 Not Found`.                                          |
| **TC_NEG_03** | `GET`    | `/posts/abc`    | Fetch resource with non-numeric ID                  | Status `400 Bad Request` or `404 Not Found`.                     |
| **TC_NEG_04** | `GET`    | `/users/-1`     | Fetch resource with negative ID                     | Status `400 Bad Request` or `404 Not Found`.                     |
| **TC_NEG_05** | `POST`   | `/posts`        | Send malformed JSON syntax in request body          | Status `400 Bad Request`.                                        |
| **TC_NEG_06** | `POST`   | `/posts`        | Send empty JSON body `{}`                           | Verify graceful mock handling or validation error (`400`/`422`). |
| **TC_NEG_07** | `PATCH`  | `/posts`        | Send `PATCH` to collection root without resource ID | Status `404 Not Found` or `405 Method Not Allowed`.              |

---

## 3. Contract, Header & Performance Test Cases

| Test ID           | Category        | Test Scenario                                                              | Expected Result                                                             |
|:------------------|:----------------|:---------------------------------------------------------------------------|:----------------------------------------------------------------------------|
| **TC_NONFUNC_01** | **JSON Schema** | Validate `/posts`, `/users`, and `/comments` payloads against JSON schemas | All required keys exist and match expected data types (`int`, `str`, etc.). |
| **TC_NONFUNC_02** | **Headers**     | Verify `Content-Type` header on JSON endpoints                             | `Content-Type` contains `application/json`.                                 |
| **TC_NONFUNC_03** | **Performance** | Measure response time on standard `GET` requests                           | Response completes within `< 2.0` seconds.                                  |