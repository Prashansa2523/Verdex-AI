import traceback
import sys
import os

try:
    print("Attempting to import app from main.py...")
    from main import app
    import uvicorn
    print("Import successful. Starting uvicorn...")
    uvicorn.run(app, host="0.0.0.0", port=8081)
except Exception as e:
    print("!!! BACKEND CRASH DETECTED !!!")
    traceback.print_exc()
    sys.exit(1)
