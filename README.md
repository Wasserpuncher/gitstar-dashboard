# 🚀 GitStar Dashboard

> **The best GitHub analytics directly in your terminal!**

An impressive terminal dashboard for GitHub - Visualize your GitHub statistics in real-time, monitor your repositories, analyze your contribution activities, and discover trending projects - all directly in your terminal with a **beautiful, modern CLI**.

---

## ✨ Features

- 📊 **Live GitHub Statistics** - Real-time data about your profile, followers, repos
- 📈 **Detailed Analysis** - Statistics about your best repositories
- 🔍 **Language Statistics** - See which programming languages you use
- 🌟 **Trending Repos** - Discover currently trending repositories
- 👥 **User Comparison** - Compare two GitHub profiles directly
- 🔎 **User Search** - Search for other GitHub users
- ⚡ **Lightning Fast** - Optimized for best performance
- 🎨 **Beautiful UI** - Modern, responsive terminal design with Rich components
- 🔑 **Token Support** - Use your GitHub token for extended limits
- 🐍 **100% Python** - Pure Python with minimal dependencies

---

## 🛠️ Installation

### Via pip (recommended)
```bash
pip install gitstar-dashboard
```

### From source
```bash
git clone https://github.com/Wasserpuncher/gitstar-dashboard.git
cd gitstar-dashboard
pip install -e .
```

### Direct with Python
```bash
python -m pip install -e .
```

---

## 🚀 Quick Start

### Show profile
```bash
gitstar profile octocat
```

### Top repositories
```bash
gitstar repos octocat --limit 20
```

### Trending repositories
```bash
gitstar trending
gitstar trending --language python
```

### Compare users
```bash
gitstar compare torvalds gvanrossum
```

### Search users
```bash
gitstar search "python developer"
```

### Check rate limit
```bash
gitstar rate-limit
```

---

## 📱 Complete Command Reference

```bash
# Show profile
gitstar profile <username>
gitstar profile <username> --token YOUR_GITHUB_TOKEN

# Show repositories
gitstar repos <username>
gitstar repos <username> --limit 20
gitstar repos octocat --limit 50

# Show trending
gitstar trending
gitstar trending --language python
gitstar trending --language javascript

# Compare users
gitstar compare <user1> <user2>
gitstar compare torvalds gvanrossum

# Search users
gitstar search "machine learning"
gitstar search "devops engineer"

# Check rate limit
gitstar rate-limit

# Show version
gitstar --version
```

---

## 🔑 GitHub Token Setup

To avoid rate limit issues and access private repos:

### Environment Variable
```bash
export GITHUB_TOKEN=ghp_xxxxxxxxxxxxxxxxxxxx
gitstar profile octocat
```

### Token in Command
```bash
gitstar profile octocat --token ghp_xxxxxxxxxxxxxxxxxxxx
```

### Create Token
1. Go to https://github.com/settings/tokens
2. Click "Generate new token"
3. Select these scopes: `repo`, `user`, `public_repo`
4. Copy the token and store it securely

---

## 📊 Use Cases

### 1. Analyze your GitHub profile
```bash
gitstar profile yourusername
```
- See your key stats
- Followers, following, repos count
- Location, website, company
- Creation and update date

### 2. Find your best repositories
```bash
gitstar repos yourusername --limit 15
```
- Sorted by stars
- Shows forks, language, description
- Direct link to repo

### 3. Programming language distribution
```bash
gitstar repos yourusername
```
- See which languages you mainly use
- Percentage distribution
- Visual charts

### 4. Compare with others
```bash
gitstar compare yourusername someoneelse
```
- Compare repos, followers, etc.
- See who has more stars
- Friendly competition

### 5. Discover trending
```bash
gitstar trending --language python
```
- Find the best new projects
- Filter by programming language
- Inspiration for new projects

---

## 🎨 Example Output (Terminal)

```
+------------------------------ GitHub Profile -------------------------------+
|                                                                             |
| The Octocat @octocat                                                        |
| No bio                                                                      |
| San Francisco                                                               |
|                                                                             |
+-----------------------------------------------------------------------------+

 Repos      8                                     Created  2011-01-25
 Followers  21231                                 Updated  2025-11-22
 Following  9
 Gists      8
 Company    @github
 Website    https://github.blog

                               Top Repositories
+-----------------------------------------------------------------------------+
| Repository  | Stars | Forks | Language | Description                        |
|-------------+-------+-------+----------+------------------------------------|
| Hello-World |   142 |     3 | -        | Hello World Repository             |
| Spoon-Knife |   267 |  1337 | -        | This your first repo!              |
+-----------------------------------------------------------------------------+

             Languages Used
+--------------------------------------+
| Language | Repositories | Percentage |
|----------+--------------+------------|
| Python   |            5 |      55.6% |
| JavaScript |          3 |      33.3% |
| C        |            1 |      11.1% |
+--------------------------------------+
```

---

## 🔧 Technology Stack

- **Framework**: Typer (CLI framework based on Click)
- **Display**: Rich (Beautiful terminal formatting)
- **HTTP**: Requests (GitHub API calls)
- **Python**: 3.8+

---

## 🚀 Performance

- ⚡ Fast API calls with caching
- 🔄 Efficient request batching
- 💾 Smart data handling
- 🎯 Optimized for large datasets

---

## 🤝 Contributing

Contributions are welcome! Here are some ideas:

- [ ] Interactive dashboard mode
- [ ] Export to JSON/CSV
- [ ] Configuration file support
- [ ] Offline mode with caching
- [ ] GitHub Actions integration
- [ ] Bash/Zsh completions
- [ ] Windows Terminal integration
- [ ] More visualizations
- [ ] Tests and coverage
- [ ] API rate limit handling

---

## 📄 License

MIT License - Free to use and modify

```
MIT License

Copyright (c) 2024 GitStar Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.
```

---

## 🌟 Give us a Star!

If you like GitStar Dashboard, please give us a ⭐ on GitHub!

---

## ❓ FAQ

**Q: How secure is my GitHub token?**
A: Tokens are stored locally only and never sent to external servers.

**Q: Does it work offline?**
A: No, you need an internet connection for GitHub API calls.

**Q: Can I use it for private repos?**
A: Yes, with a valid GitHub token you have access to private repos.

**Q: Is there a web interface?**
A: Currently terminal only. Web interface may come later.

---

## 📞 Support

Having issues? Open an issue on GitHub!

https://github.com/Wasserpuncher/gitstar-dashboard/issues

---

## 🎯 Roadmap

- [ ] Dashboard mode with live updates
- [ ] Contribution graph visualization
- [ ] Repository language breakdown charts
- [ ] User activity timeline
- [ ] Batch operations for multiple repos
- [ ] Export functionality
- [ ] Color themes
- [ ] Configuration file (.gitstarrc)

---

**Made with ❤️ by the GitStar Community**
