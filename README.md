# CS361-overload-detector

---

# Overload Detector Microservice

## What Does This Microservice Do?

The **Overload Detector Microservice** determines whether a user is overloaded based on their **weekly workload** and configured **weekly capacity**.

The service calculates the total estimated hours of tasks and compares it to the configured weekly capacity.

It returns one of the following statuses:

* **Not overloaded** – workload is below the near-overload threshold
* **Near overload** – workload is between the threshold and full capacity
* **Overloaded** – workload exceeds the weekly capacity

---

# How Do I Request Data from This Microservice?

The service provides two HTTP endpoints.

### 1. Configure Capacity and Threshold

Endpoint:

```
POST /config
```

Example request:

```json
{
  "weekly_capacity": 20,
  "near_threshold": 80
}
```

Example using curl:

```
curl -X POST http://localhost:8000/config \
-H "Content-Type: application/json" \
-d '{"weekly_capacity":20,"near_threshold":80}'
```

---

### 2. Detect Overload Status

Endpoint:

```
GET /detect_overload
```

Query parameter:

| Parameter | Description                                  |
| --------- | -------------------------------------------- |
| tasks     | Comma-separated list of estimated task hours |

Example request:

```
http://localhost:8000/detect_overload?tasks=5,8,4
```

---

# How Will I Receive Data from This Microservice?

The service returns a **JSON response** containing workload information and overload status.

Example response:

```json
{
  "total_workload": 17,
  "weekly_capacity": 20,
  "load_percentage": 85,
  "status": "Near overload"
}
```

Response fields:

| Field           | Description                |
| --------------- | -------------------------- |
| total_workload  | Sum of task hours          |
| weekly_capacity | Configured weekly capacity |
| load_percentage | Workload percentage        |
| status          | Overload status            |
