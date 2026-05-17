# Guild Wars 2 / Steam Price Tracker

A Python automation script that automatically checks the Steam Store API to see if Guild Wars 2 expansions or related games are on sale, and sends a notification directly to a Discord channel via a webhook.

This project is configured to run automatically every day using GitHub Actions, meaning it runs completely in the cloud without needing a local computer to be turned on.

## Features
1) Live Price Checking- Queries the official Steam API to fetch current pricing and discount percentages for specific games.
2) Discord Notifications- Formats a clean message and automatically posts it to a Discord channel if a sale is detected.
3) Cloud Automation- Uses a GitHub Actions workflow to run the script on a schedule.
4) Environment Security- Uses environment variables to hide the sensitive Discord Webhook URL, keeping it safe from being exposed in public commits.


## Tech Stack
Language: Python
Libraries: Requests (for handling API communication)
Automation: GitHub Actions


