# Calibre News Sender

A Bash .sh script to download news using Calibre and send it to your Kindle. Activating this on a cronjob allows automated news downloads sent to your kindle

## Installation

1. Install Calibre on your terminal (see calibre website for details)

2. Setup a GMX email account - follow instruction on Calibre website to allow automated emails to be sent through to your kindle

3. Install uv and sync to create your .venv

```bash
uv sync
```

## Usage

Create a `.env` file with the following:
```
GMX_PASSWORD='your_email_GMX_password'
GMX_EMAIL='your_GMX_email_address'
TO_EMAIL='your_kindle_email_address'
RECIPE_NAME='calibre_news_recipe_name'  # eg. 'BBC News'
```

in your bash terminal run the .sh file to immediately download and send to your kindle.

`./send_news_to_kindle.sh`

## Schedule News Downloads

If all the above is working then you can create a cronjob to schedule the run. For example to run it every Friday at 6am:

1. Open cronjob schedules `crontab -e`
2. Enter cronjob with logging

`0 6 * * 5 /bin/bash /home/user_name/calibre-kindle/send_news_to_kindle.sh >> /home/user_name/calibre-kindle/send_news.log 2>&1`

## License

[MIT](https://choosealicense.com/licenses/mit/)
