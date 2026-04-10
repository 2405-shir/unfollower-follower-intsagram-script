def parse_input(prompt):
    """Collect multi-line input of username/display name pairs."""
    print(prompt)
    print("(Enter username and optional display name on alternating lines.")
    print(" When done, type 'DONE' on a new line and press Enter)\n")

    entries = {}
    lines = []

    while True:
        line = input().strip()
        if line.upper() == "DONE":
            break
        if line:
            lines.append(line)

    # Parse: odd lines = usernames, even lines = display names (optional)
    i = 0
    while i < len(lines):
        username = lines[i].lstrip("@").lower()
        # Check if next line is a display name (doesn't look like a username)
        if i + 1 < len(lines):
            next_line = lines[i + 1]
            # If next line contains spaces or starts with uppercase, treat as display name
            if " " in next_line or (next_line and next_line[0].isupper() and "." not in next_line and "_" not in next_line):
                entries[username] = next_line
                i += 2
            else:
                entries[username] = username
                i += 1
        else:
            entries[username] = username
            i += 1

    return entries


def main():
    print("=" * 50)
    print("   Instagram Non-Follower Finder")
    print("=" * 50)
    print()

    # Get followers
    followers = parse_input("📋 Step 1: Paste your FOLLOWERS list below:")
    print(f"\n✅ Got {len(followers)} follower(s).\n")

    # Get followings
    followings = parse_input("📋 Step 2: Paste your FOLLOWINGS list below:")
    print(f"\n✅ Got {len(followings)} following(s).\n")

    # Find who you follow but don't follow back
    not_following_back = {
        username: display
        for username, display in followings.items()
        if username not in followers
    }

    # Results
    print("=" * 50)
    print(f"   People NOT following you back ({len(not_following_back)})")
    print("=" * 50)

    if not_following_back:
        for i, (username, display) in enumerate(not_following_back.items(), 1):
            if display != username:
                print(f"  {i}. {display} (@{username})")
            else:
                print(f"  {i}. @{username}")
    else:
        print("  🎉 Everyone you follow is following you back!")

    print()

    # Bonus: who follows you but you don't follow back
    you_dont_follow = {
        username: display
        for username, display in followers.items()
        if username not in followings
    }

    if you_dont_follow:
        print("=" * 50)
        print(f"   Followers you don't follow back ({len(you_dont_follow)})")
        print("=" * 50)
        for i, (username, display) in enumerate(you_dont_follow.items(), 1):
            if display != username:
                print(f"  {i}. {display} (@{username})")
            else:
                print(f"  {i}. @{username}")
        print()


if __name__ == "__main__":
    main()
