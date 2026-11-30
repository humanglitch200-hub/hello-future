# Temperature Converter
def c_to_f(c):
   return (c * 9/5) + 32

def main():
    celsius = float(input("Enter temperature in Celsius: "))
    fahrenheit = c_to_f(celsius)
    print(f"{celsius}°C = {fahrenheit}°F)

if __name__ == "__main__":
    main()

## Features
- Takes Celsius input from the user
- Outputs the equivalent Fahrenheit temperature

## How to Run
```bash
python main.py

