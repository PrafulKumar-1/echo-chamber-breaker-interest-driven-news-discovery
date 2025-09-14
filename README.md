```markdown
# Echo Chamber Breaker: Interest-Driven News Discovery

## Overview

This project aims to personalize a news feed by recommending articles relevant to a user's stated interests. The core goal is to provide users with diverse news content that aligns with their interests while subtly exposing them to viewpoints outside their established filter bubble, effectively breaking down echo chambers. This is achieved through a recommendation system that considers user interests and diversifies the recommendations to include articles with different perspectives on similar topics.

## How to Run

1.  **Clone the repository:**
    ```bash
    git clone <repository_url>
    cd echo-chamber-breaker
    ```

2.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the application:**
    ```bash
    python main.py
    ```

## Example Output

After running `main.py`, the application will process user interests (either provided as input or read from a configuration file, depending on the implementation) and output a list of recommended news articles. Each article recommendation will typically include the article title, a brief description, the source, and a relevance score (indicating how well the article aligns with the user's stated interests). The system also aims to provide a diversity score or indicator suggesting how different the viewpoint presented in the article is from the user's established perspective.  The exact format of the output will depend on the specific implementation of `main.py`.
```