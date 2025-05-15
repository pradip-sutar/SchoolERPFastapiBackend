from main import app
import uvicorn


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)


#  pyinstaller --onefile --name School_FAPI --hidden-import=passlib.handlers.bcrypt run.py   
# the above command is use to bind the dependency with the exe file