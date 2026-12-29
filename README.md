# FastAPI items

Written with AI assistance while following [ProgrammingKnowledge · How to implement all CRUD APIs in FastAPI](https://www.youtube.com/watch?v=ZlfSG_ptueI).

## Setup

Tested with Python 3.12. From the repository root, create and activate a virtual environment.

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows PowerShell use `.\.venv\Scripts\Activate.ps1` for activation.

## Run the exercise

Follow the [database setup](https://www.youtube.com/watch?v=ZlfSG_ptueI&t=94s), [item model](https://www.youtube.com/watch?v=ZlfSG_ptueI&t=191s), and [four operations](https://www.youtube.com/watch?v=ZlfSG_ptueI&t=334s).

```sh
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

Open [Swagger UI](http://127.0.0.1:8000/docs) and select **Try it out** for each request. SQLite saves the records in `items.db`. Use the IDs returned on creation.

| Method | Path | Practice step |
| --- | --- | --- |
| POST | `/items/` | Create `{"name":"Sugar","quantity":1,"price":4}` and then `{"name":"Tea","quantity":2,"price":7}` |
| GET | `/items/{item_id}` | Read the sugar record |
| PUT | `/items/{item_id}` | Replace it with `{"name":"Sugar","quantity":5,"price":4}` |
| DELETE | `/items/{item_id}` | Remove sugar, then try reading it again |

Following the [video demonstration](https://www.youtube.com/watch?v=ZlfSG_ptueI&t=798s), a missing item returns `{"error":"Item not found"}` with HTTP 200. Invalid input returns HTTP 422. Stop the server with Ctrl+C and restart it to confirm that tea remains.
