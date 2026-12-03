# Bond: License to Binge

This website is important to me because it was the first time I've ever used Django. I got to pick what my site would be about, and I had just finished binge watching all 25 James Bond films, so that was my inspiration. I have a front-end web development degree, so this website was my opportunity to show off some of the skills I've built up while learning how Django handles the back end.

## How to Run the Project

Requires **Python 3.12 or newer** and **git** installed.

1. Clone the repository and move into the project folder:
   ```bash
   git clone https://github.com/jgvaldez84/APC330.git
   cd APC330/BondLicenseToBinge
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   ```
   - Windows: `.venv\Scripts\activate`
   - macOS/Linux: `source .venv/bin/activate`
3. Install the requirements:
   ```bash
   pip install -r requirements.txt
   ```
4. Set up the database and load the Bond and film data:
   ```bash
   python manage.py migrate
   python manage.py loaddata bond_films
   ```
5. Start the server:
   ```bash
   python manage.py runserver
   ```
6. Open http://127.0.0.1:8000/ in your browser.

If you don't have git, click the green **Code** button on this page, choose **Download ZIP**, unzip it, and start from step 2 inside the `BondLicenseToBinge` folder.

## Notes

- `website/fixtures/bond_films.json` holds the actor and film data that the survey uses. That's why step 4 includes `loaddata`.
- The database file and secret key are not included in this repository. A placeholder key is used for local development. To run the site anywhere beyond your own computer, set the `DJANGO_SECRET_KEY` and `DJANGO_DEBUG=False` environment variables.
