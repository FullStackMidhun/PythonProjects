import requests
from rich import print
from rich.panel import Panel

URL = 'https://dummyjson.com/quotes/random'

def generate_quote():
  try:
      response = requests.get(URL)
      data = response.json()
      print(Panel(f"{data['quote']}\n\n- {data['author']}", style="green"))
  except Exception as e:
      print(e)

def main():
  while True:
    choice = input("Enter your choice (1. Give a quote 2. Exit)")
    if choice == '1':
      generate_quote()
    elif choice == '2':
      break
    else:
      print("Invalid choice!")
  print("Bye...")

if __name__ == '__main__':
  main()
