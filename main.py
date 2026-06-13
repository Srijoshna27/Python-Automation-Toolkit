from utils.logger import setup_logger
from file_utils.organizer import FileOrganizer
from file_utils.renamer import FileRenamer
from data_utils.csv_processor import CSVProcessor
from data_utils.excel_processor import ExcelProcessor
from api_utils.github_api import GitHubAPI
from utils.helpers import save_json
from api_utils.email_sender import EmailSender
from api_utils.weather_api import WeatherAPI
from scheduler.task_scheduler import TaskScheduler

logger = setup_logger()

def show_menu():

    print("\n===== Python Automation Toolkit =====")

    print("1. Organize Files")
    print("2. Rename Files")
    print("3. Process CSV")
    print("4. Process Excel")
    print("5. GitHub API")
    print("6. Send Email")
    print("7. Weather Report")
    print("8. Scheduler")
    print("9. Exit")


while True:

    show_menu()

    choice = input("\nEnter your choice: ")

    if choice == "1":
        folder = input("\nEnter folder path: ")
        organizer = FileOrganizer(folder)
        result = organizer.organize_by_extension()
        print(result)
        input("\nPress Enter to continue...")

    elif choice == "2":
        folder = input( "\nEnter folder path: ")
        prefix = input( "Enter file prefix: ")
        renamer = FileRenamer(folder)
        result = renamer.bulk_rename(prefix)
        print(result)
        input("\nPress Enter to continue...")

    elif choice == "3":
         csv_file = input("\nEnter CSV file path: ")
         processor = CSVProcessor(csv_file)
         processor.load_data()
         processor.clean_data()
         result = processor.save_data("outputs/cleaned_data.csv")
         print(result)
         input("\nPress Enter to continue...")

    elif choice == "4":
         excel_file = input("\nEnter Excel file path: ")
         processor = ExcelProcessor(excel_file)
         processor.load_excel()
         print("\nSummary:")
         print(processor.get_summary())
         result = processor.save_excel("outputs/employees_output.xlsx")
         print(result)
         input("\nPress Enter to continue...")
    
    elif choice == "5":
         username = input("\nEnter GitHub username: ")
         github = GitHubAPI()
         repos = github.get_user_repos(username)
         save_json(repos,"outputs/repos.json")
         print(f"\nTotal repositories: {len(repos)}" )
         print("Repository data saved to repos.json")
         input("\nPress Enter to continue...")     

    elif choice == "6":
         sender_email = input("\nEnter sender email: ")
         sender_password = input("Enter Gmail App Password: ")
         receiver_email = input("Enter receiver email: ")
         subject = input("Enter subject: ")
         body = input("Enter email message: ")
         email = EmailSender()
         result = email.send_email(
         sender_email,
         sender_password,
         receiver_email,
         subject,
         body
        )
         print(result)
         input("\nPress Enter to continue...")

    elif choice == "7":
         api_key = input("\nEnter OpenWeather API Key: ")
         city = input("Enter city name: ")
         weather = WeatherAPI(api_key)
         data = weather.get_weather(city)
         if "error" in data:
             print(f"Error: {data['error']}")
         else:
             print("\nWeather Report")
             print("-" * 30)
             print( f"City: {data['name']}")
             print(f"Temperature: {data['main']['temp']}°C")
             print(f"Feels Like: {data['main']['feels_like']}°C")
             print(f"Humidity: {data['main']['humidity']}%")
             print(f"Condition: {data['weather'][0]['description']}")
         input("\nPress Enter to continue...")

    elif choice == "8":
         interval = int(input("\nEnter interval in seconds: "))
         def my_task():
          print("\nAutomation Toolkit Task Running...")
         scheduler = TaskScheduler()
         scheduler.run_task(my_task,interval)

    elif choice == "9":
        logger.info("Application Closed")
        break

    else:
        print("Invalid Choice")