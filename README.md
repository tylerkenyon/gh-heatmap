# gh-heatmap

ur github contribution graph, but in the terminal. no api token needed, it just reads the profile page.

## use

    python heat.py username

shows the last year as a grid plus current/longest streak.

## output

    username
          ░▒▓█   less -> more

          ░░░░░░▓▓▒▒░░░░░░░░▒▒▒░░░░
          ▒▒▒▓▓▓▓▓▓░░▓▓▓▓▓▓▓▒▒▒▒▓▓▓
          ...

    current streak: 4 days
    longest streak: 21 days
