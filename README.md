# Automatic Social Media

A lightweight Python application for automating social media publications through scheduled posts and official platform APIs.

## About

Automatic Social Media is a personal project designed to simplify and automate the process of publishing content on social media platforms.

The initial approach uses a filesystem-based structure to organize posts, allowing the application to identify scheduled publications, process their content, and send them to the corresponding social media platform through its API.

The project is currently in its initial development stage.

## Planned Features

- [ ] Filesystem-based post management.
- [ ] Automatic detection of scheduled posts.
- [ ] Post validation (image and description).
- [ ] Scheduled publication processing.
- [ ] Social media API integrations.
- [ ] Publication status management.
- [ ] Logging and error handling.

## Project Structure

```text
automatic-social-media/
│
├── posts/
│   ├── scheduled/
│   ├── published/
│   └── failed/
│
├── logs/
│
├── src/
│   └── automatic_social_media/
│       ├── core/
│       ├── integrations/
│       ├── services/
│       └── storage/
│
├── tests/
│
├── main.py
├── LICENSE
└── README.md
```

## How It Works

The application follows a filesystem-based workflow:

1. Posts are placed inside the `posts/scheduled/` directory.
2. Each post is stored in its own folder, containing the media file and its description.
3. The application scans the directory and identifies scheduled publications.
4. When the scheduled time is reached, the application sends the content to the corresponding social media API.
5. After processing, the post is moved to either `published/` or `failed/`.

### Post Directory Example

```text
posts/
└── scheduled/
    └── instagram_2026-12-21_14-30/
        ├── post.png
        └── description.md
```

## Technologies

- **Python** — Core application development.
- **OS / Pathlib** — Filesystem management.
- **Requests** — HTTP communication with external APIs.
- **Python-dotenv** — Environment variable management.

## Future Development

The project may evolve into a cloud-hosted backend service, with a REST API, database integration, asynchronous task processing, and a web-based management interface.

## License

This project is licensed under the [MIT License](LICENSE).