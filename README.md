[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/MicrosoftDocs/mslearn-advanced-copilot)

# Apply advanced GitHub Copilot techniques
Discover new ways to leverage advanced GitHub Copilot techniques within a Python repository to implement an interactive HTML form and an Application Programming Interface (API) endpoint. 
Gain more practical experience by using this repository that contains a Python Web Application that hosts a Travel Weather API.

[![Powered by Awesome Copilot](https://img.shields.io/badge/Powered_by-Awesome_Copilot-blue?logo=githubcopilot)](https://aka.ms/awesome-github-copilot)

## Requirements

1. Enable your [GitHub Copilot service](https://github.com/github-copilot/signup)
1. Open [this repository with Codespaces](https://codespaces.new/MicrosoftDocs/mslearn-copilot-codespaces-python)

## 🚀 Getting Started

### Prerequisites

- Python 3.10 or higher
- pip (Python package installer)

### Installation and Setup

#### Option 1: Using GitHub Codespaces (Recommended)

1. Click the "Open in GitHub Codespaces" badge above
2. The environment will automatically set up with all dependencies
3. The server will start automatically on port 8000

#### Option 2: Local Development

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd mslearn-advanced-copilot
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the application**
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

6. **Access the API**
   - Open your browser and navigate to: `http://localhost:8000`
   - API documentation (Swagger UI): `http://localhost:8000/docs`
   - OpenAPI schema: `http://localhost:8000/.well-known/openapi.json`

### Running Tests

Execute the test suite using pytest:

```bash
pytest test_main.py -v
```

Or run specific tests:

```bash
pytest test_main.py::test_cities_spain -v
```

## 📚 API Endpoints

The Travel Weather API provides the following endpoints:

- `GET /` - Redirects to the API documentation
- `GET /countries` - Returns a list of all available countries
- `GET /countries/{country}/cities` - Returns a list of cities for a specific country
- `GET /countries/{country}/{city}/{month}` - Returns historical weather data (high/low temperatures) for a specific city and month

### Example Requests

```bash
# Get all countries
curl http://localhost:8000/countries

# Get cities in Spain
curl http://localhost:8000/countries/Spain/cities

# Get weather data for Seville in January
curl http://localhost:8000/countries/Spain/Seville/January
```

## 📁 Project Structure

```
.
├── main.py              # FastAPI application and route definitions
├── test_main.py         # Test suite for the API endpoints
├── weather.json         # Historical weather data
├── requirements.txt     # Python dependencies
├── .devcontainer/       # Dev container configuration
├── .well-known/         # OpenAPI schema storage
└── README.md           # Project documentation
```

## 💪🏽 Exercise
The current API is not exposing country/{country} which needs to be implemented to list cities. The route should allow only GET HTTP requests with a JSON response providing information from the historical high and low for that country, city, and given month.

As with any implementation, this addition should include at least one test function to work with the pytest runner and test framework. 

### 🛠 Step 1: Add a new route 
On our first exercise we will create a new route in our API. Go to the [main.py](main.py) file, and by using the inline chat with the following command `ctrl` + `i` (on Windows) or  `cmd` + `i`(on Mac) ask GitHub Copilot to help you create a new API that shows you the cities of a country. 

`> Create a new route that exposes the cities of a country.`

This prompt should give you something similar like this:

```python
# Create a new route that exposes the cities of a country:
@app.get('/countries/{country}')
def cities(country: str):
    return list(data[country].keys())
```

Note: Try your new route and refine your prompt until the result is as desired.

### 🔎 Step 2: Create a test
Now that you have created a new route, let's create a test with Copilot Chat for this route that uses Spain as the country. Remember to select your code and ask Copilot Chat to help you with this specific API that we just have created.

`> /tests help me to create a new test for this route that uses Spain as the country.`

![Copilot Chat image example](./images/ideascopilot.png)

Once Copilot has helped you to create your test, try it. If this is not functioning as expected, feel free to share those details with Copilot in the chat. For example:

`> This test is not quite right, it is not including cities that doesn't exist. Only Seville is part of the API.`

It should give you another solution. Keep trying until you achieve the desired result.

### 🐍 Step 3: Use an agent to write the project
During this step we will be using an agent (workspace) to write the project documentation on how to run this project. In the GitHub Copilot Chat, we will try the following prompt:

`> @workspace help me to use an agent to write the project documentation on how to run it .`

Finally, verify the new endpoint is working by trying it out by going to the `/docs` endpoint and confirming that the endpoint shows up.

🚀 Congratulations, through the exercise, you haven't only used copilot to generate code but also done it in an interactive and fun way! You can use GitHub Copilot to not only generate code, but write documentation, test your applications and more.

## 🛠️ Development

### Code Style

This project follows **PEP 8** Python coding standards. See [.github/instructions/python.instructions.md](.github/instructions/python.instructions.md) for detailed coding conventions.

### Adding New Weather Data

To add weather data for new countries or cities, edit the [weather.json](weather.json) file following the existing structure:

```json
{
  "CountryName": {
    "CityName": {
      "MonthName": {"high": 75, "low": 55}
    }
  }
}
```

## 🐛 Troubleshooting

### Port Already in Use
If port 8000 is already in use, specify a different port:
```bash
uvicorn main:app --reload --port 8001
```

### Virtual Environment Issues
If you encounter issues with the virtual environment, try recreating it:
```bash
deactivate  # if currently in a venv
rm -rf venv
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```

# Legal Notices

Microsoft and any contributors grant you a license to the Microsoft documentation and other content
in this repository under the [Creative Commons Attribution 4.0 International Public License](https://creativecommons.org/licenses/by/4.0/legalcode),
see the [LICENSE](LICENSE) file, and grant you a license to any code in the repository under the [MIT License](https://opensource.org/licenses/MIT), see the
[LICENSE-CODE](LICENSE-CODE) file.

Microsoft, Windows, Microsoft Azure and/or other Microsoft products and services referenced in the documentation
may be either trademarks or registered trademarks of Microsoft in the United States and/or other countries.
The licenses for this project do not grant you rights to use any Microsoft names, logos, or trademarks.
Microsoft's general trademark guidelines can be found at http://go.microsoft.com/fwlink/?LinkID=254653.

Privacy information can be found at https://privacy.microsoft.com/en-us/

Microsoft and any contributors reserve all other rights, whether under their respective copyrights, patents,
or trademarks, whether by implication, estoppel or otherwise.