import sys


def bubbleSort(PValues: list[int], PAsc: bool = True) -> None:
    for Iteration in range(len(PValues) - 1):
        Swapped = False

        for CurrentIndex in range(len(PValues) - Iteration - 1):
            LeftValue = PValues[CurrentIndex]
            RightValue = PValues[CurrentIndex + 1]

            if PAsc and LeftValue > RightValue:
                PValues[CurrentIndex] = RightValue
                PValues[CurrentIndex + 1] = LeftValue
                Swapped = True
            elif not PAsc and LeftValue < RightValue:
                PValues[CurrentIndex] = RightValue
                PValues[CurrentIndex + 1] = LeftValue
                Swapped = True

        if not Swapped:
            break

    return None


def readValues(Filename: str) -> list[int]:
    with open(Filename, "r", encoding="UTF-8") as File:
        return [
            int(Line.strip())
            for Line in File
            if Line.strip() != ""
        ]


def main() -> None:
    print("Program starting.")

    if len(sys.argv) == 2:
        Filename = sys.argv[1]
        print(f"The filename '{Filename}' was passed via CLI.")
    else:
        Filename = input("Insert filename: ")

    Values = readValues(Filename)
    print(f"Raw '{Filename}' -> {', '.join(map(str, Values))}")

    AscendingValues = Values.copy()
    bubbleSort(AscendingValues)
    print(f"Ascending '{Filename}' -> {', '.join(map(str, AscendingValues))}")

    DescendingValues = Values.copy()
    bubbleSort(DescendingValues, False)
    print(f"Descending '{Filename}' -> {', '.join(map(str, DescendingValues))}")


if __name__ == "__main__":
    main()