def main():
    date = input("Enter a date (mm/dd/yyyy): ")
    months = ["January", "February", "March", "April", "May", "June",
              "July", "August", "September", "October", "November", "December"]
    month, day, year = date.split("/")
    month_name = months[int(month) - 1]
    print(f"{month_name} {int(day)}, {year}")

if __name__ == "__main__":
    main()