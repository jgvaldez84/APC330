# Bond: License to Binge

Bond: License to Binge is a Django fan site I built for APC 440 Web Development, with a page for each of the six actors who played James Bond and a survey where visitors pick their favorite Bond and film. This website is important to me because it was the first time I've ever used Django. I got to pick what my site would be about, and I had just finished binge watching all 25 James Bond films, so that was my inspiration. I have a front-end web development degree, so this website was my opportunity to show off some of the skills I've built up while learning how Django handles the back end.

## How to Run the Project

You will need **Python 3.12 or newer** and **git** installed.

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

## Features

- A landing page with a link that starts the tour at the first Bond
- A page for each actor (Connery, Lazenby, Moore, Dalton, Brosnan, and Craig) with my thoughts on his run and a list of his films, each page with its own styling
- A "Who is your favorite Bond?" survey that loads the actors and their films from the database and responds to your picks

## Technology Used

- Python and Django 6.0
- SQLite database with two related models (`Bond` and `Film`)
- HTML templates and CSS, with Google Fonts

## What I'm Proud Of

Giving each Bond era its own look while keeping the site consistent, and connecting the survey to real data from the database instead of hard-coding it.

## Possible Future Work

- Save survey votes and show results for the most popular Bond and film
- Deploy the site online so it can be viewed without running it locally
- Add film posters and more details for each movie

## Notes

- `website/fixtures/bond_films.json` holds the actor and film data that the survey uses. That's why step 4 includes `loaddata`.
- The database file and secret key are not included in this repository. A placeholder key is used for local development. To run the site anywhere beyond your own computer, set the `DJANGO_SECRET_KEY` and `DJANGO_DEBUG=False` environment variables.
