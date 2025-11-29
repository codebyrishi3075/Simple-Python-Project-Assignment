import logging

logging.basicConfig(
    filename="user_activity.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


logging.info("Program Sorted.")

user = input("Enter Your Name: ")
logging.info(f'User Entered Name: {user}')


task = input("Enter Any Task Name: ")
logging.info(f"User Made Task: {task}")


logging.info("Program Ended.")