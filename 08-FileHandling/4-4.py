with open("08-FileHandling/it_company.csv", "r") as file:
        for times, row in enumerate(file, 1):
            print(row, end="")
            if times >= 5:
                break
        while True:
            enter_pressed = input("Press Enter Key:...")
            for times, row in enumerate(file, 1):
                print(row, end="")
                if times >= 5:
                    break
