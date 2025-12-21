from dotenv import *
import os
load_dotenv()

print(type(os.getenv("NAME")))
# set_key(".env","NAME",BABU)