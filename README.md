# Raji

Raji is a simple command-line tool for playing a random verse  from the quran. It’s built to help you test your memorization by listening to a verse and reciting the following ones.

## Features

*   Play random verses from the Quran.
*   Play the next verse or repeat the last played verse.
*   Specify a range of chapters to listen to.
*   Caches audio files to minimize network usage.

## Installation

**prerequists**
- git
- Python 3
- `mpv` media player

1.  Clone the repository:
    ```bash
    git clone https://github.com/hayook/raji.git
    ```
2.  Install the dependencies:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

To start the application, run the `raji.py` script:

```bash
python raji.py [start_surah] [end_surah]
```

*   `start_surah` (optional): The starting chapter number (1-114).
*   `end_surah` (optional): The ending chapter number (1-114).

### Commands

*   `p`: Play a random verse.
*   `r`: Repeat the last played verse.
*   `n`: Play the next verse.
*   `i`: Show information about the current session.
*   `?`: Show the help message.
*   `c`: Clear the console.
*   `q`: Quit the application.
