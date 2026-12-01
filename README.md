# PlayWise

My app helps gamers decide which games to buy by comparing different prices, the gameplay, and ratings.

> A course project for **MIST 4600: Computer Programming in Business** at the University of Georgia's Terry College of Business (Fall 2026).

## Problem
The problem is gamers have so many different games to choose from. This can make the buyers feel uncomfortable or even overwhelmed when trying to decide between games. My app takes games and puts them into categories to best fit what you need based on genre and hours of play. Then you make your buying decision then.
## What it does
PlayWise analyzes a dataset of 1,000 Steam games to help gamers make more informed purchasing decisions based on player ratings, price, and average gameplay hours.
## Live Web App

[Launch PlayWise](https://playwise.streamlit.app/)

PlayWise is also available as an interactive web application built with Streamlit. Users can select a category and view the top 10 recommended games without running any Python code.
The application answers three main questions:
1. **Sub-question 1:** Which action games have the best ratings regardless of price? Ranks action games based on the percentage of positive player reviews.
2. **Sub-question 2:** Which games offer the most gameplay per dollar? Calculates and ranks games based on the amount of gameplay users receive for their money.
3. **Sub-question 3:** Which strategy games have the highest player ratings? Identifies the highest-rated strategy games based on player reviews.

The application also integrates the CheapShark API to retrieve retailer prices for selected games and calculate their gameplay value. These results allow gamers to compare their options and make purchasing decisions based on their individual preferences and budget.
## Data
The [Steam Games Dataset](https://www.kaggle.com/datasets/artermiloff/steam-games-dataset) on Kaggle, collected in March 2025. The dataset is shared under the MIT License by its creator, artermiloff. This repo uses `steam_games.csv`, a smaller file made for the course: the 1,000 games with the most reviews.

## Built with
- Python and pandas for data analysis
- Google Colab for development
- CheapShark API for retailer price comparisons
- Requests library for accessing the API
- Streamlit for the interactive web application
## How to run it

1. Open the project notebook in Google Colab using the link below.
2. Click Runtime and select Run all.
3. View the results for each sub-question and the final recommendation.

[Open in Google Colab](https://colab.research.google.com/github/lawcarp5-bit/steam-game-value-finder/blob/main/https_github_com_lawcarp5_bit_steam_game_value_finder.ipynb)

No downloads or API keys are required.

## Example output

| Category | Game | Result |

| Best-rated action game | HoloCure | 99% positive rating |

| Most gameplay per dollar | Killing Floor 2 | 182.68 hours per dollar |

| Best-rated strategy game | Balatro | 98% positive rating |

These results are based on the March 2025 Steam dataset. The data list the top 10 games
The CheapShark API also provides retailer prices to help
gamers make purchasing decisions.

## AI Use Disclosure
I used AI tools: Yes

Tools: ChatGPT

What I asked: I asked ChatGPT to write Python code to answer my three sub-questions, help integrate the CheapShark API, create a class, and fix errors in the project. I also used ChatGPT to help make my Python functions into the web application.

What I added, changed, or fixed in the AI's output: The AI kept only giving me the top game, so I changed it to the top 10 just in case a player already has the game or has played it. I also went side by side with it connecting to CheapShark so I could learn how to set it up.

What I designed and wrote entirely myself: I got the dataset, developed the project idea, and created my three sub-questions. I worked with AI to ensure the code ran smooth with my project goals and helped answer my sub-questions.

I understand every line of code I am submitting: Yes

## Author
Lawrence Carpenter 4600 Fall '26
