# Photos and videos

## Add a photo or video from GitHub

1. Open the repository and select **site → assets**.
2. Select **Add file → Upload files**. If this is hidden on mobile, try your browser's desktop website view.
3. Choose the approved photo or MP4 video. Use a simple lowercase filename, such as `mackay-stage-event.webp` or `wedding-led-display.mp4`.
4. Review and commit the upload with a clear message, such as `Add Mackay concert photos`.
5. Edit `README.md` to add a photo or video link if you want it featured on the repository main page.
6. For an optional local website preview, run `python scripts/build.py`. New images and MP4 files are discovered in that local build only.

**Uploading here does not currently publish to jjtechmackay.com.** A separate deployment is required. The public repository is not private photo storage.

## Custom captions and video titles

Open `site/gallery.json` and use the pencil icon. Add a photo to the `photos` list:

```json
{
  "src": "assets/mackay-stage-event.webp",
  "alt": "Blue LED screen backdrop at a Mackay stage event",
  "caption": "Mackay stage setup"
}
```

Add a video to the `videos` list:

```json
{
  "src": "assets/wedding-led-display.mp4",
  "poster": "assets/wedding-poster.jpg",
  "title": "Wedding LED display"
}
```

The `poster` field is optional. Use commas between entries and preserve valid JSON. The optional local build checks referenced files and JSON syntax.

## Replace or remove media

To replace a file while preserving its current gallery position, upload the replacement using the same filename. To remove a file, delete both the asset and its entry in `gallery.json`. Keep poster images referenced by videos. The site keeps existing videos' original uploaded audio and does not autoplay them.

## File recommendations

- Photos: WebP or JPEG, around 1600 pixels wide where practical.
- Videos: MP4 with browser-compatible H.264 video and AAC audio.
- Keep clips short and compressed for mobile visitors. Large video libraries are better served by dedicated media hosting.
- GitHub browser upload limits apply; if a file is too large, use Git or an appropriate media hosting service.
- Publish only media you have permission to display. Include readable descriptions for accessibility.
