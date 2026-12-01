import datetime as dt
import requests

GRAPHQL_URL = "https://leetcode.com/graphql"

HEADERS = {
    "Content-Type": "application/json",
    "Referer": "https://leetcode.com",
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/58.0.3029.110 Safari/537.36"
    )
}

DAILY_QUERY = """
query {
  activeDailyCodingChallengeQuestion {
    date
    link
    question {
      title
      titleSlug
    }
  }
}
"""

RECENT_AC_QUERY = """
query($u: String!, $n: Int!) {
  recentAcSubmissionList(username: $u, limit: $n) {
    title
    titleSlug
    timestamp
  }
}
"""


def current_day():
    return dt.date.today()


def gql(query, variables=None):
    response = requests.post(
        GRAPHQL_URL,
        json={
            "query": query,
            "variables": variables or {}
        },
        headers=HEADERS,
        timeout=10
    )

    response.raise_for_status()

    body = response.json()

    if body.get("errors"):
        raise RuntimeError(f"GraphQL error: {body['errors']}")

    return body["data"]


def get_daily():
    daily = gql(DAILY_QUERY)["activeDailyCodingChallengeQuestion"]

    question = daily["question"]

    return {
        "title": question["title"],
        "title_slug": question["titleSlug"],
        "url": "https://leetcode.com" + daily["link"],
        "date": daily["date"]
    }


def get_recent_submissions(username, limit=20):
    data = gql(
        RECENT_AC_QUERY,
        {
            "u": username,
            "n": limit
        }
    )

    return data["recentAcSubmissionList"]


def check_solved(username):
    daily = get_daily()
    submissions = get_recent_submissions(username)

    today = current_day()
    solved = False

    debug_lines = [
        f"daily={daily['title_slug']} today={today}"
    ]

    for s in submissions:
        submission_day = dt.datetime.fromtimestamp(int(s["timestamp"])).date()
        is_today = submission_day == today
        slug_match = (s["titleSlug"] == daily["title_slug"])

        debug_lines.append(
            f"{s['titleSlug']} "
            f"on {submission_day} "
            f"today={is_today} "
            f"slug_match={slug_match}"
        )

        if is_today and slug_match:
            solved = True
            break

    if not submissions:
        debug_lines.append(
            "No submissions returned. "
            "Username may be incorrect or profile may be private."
        )

    return solved, daily, "\n".join(debug_lines)
