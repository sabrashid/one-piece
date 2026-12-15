# TCB One Piece notifier

Runs on GitHub Actions (free), hourly Wed-Fri. Posts to Discord through a webhook.

## Setup
1. **Webhook:** in the Discord channel → Edit Channel → Integrations → Webhooks → New Webhook → name it / give it an icon → Copy Webhook URL.
   (Needs Manage Webhooks in that server. If you don't have it, ask a mod to make one and send you the URL.)
2. **Repo:** make a new GitHub repo (public = unlimited free minutes; private is fine too, this uses ~1-2% of the free quota). Upload everything in this folder, including the `.github` folder.
3. **Secrets:** repo → Settings → Secrets and variables → Actions → New repository secret:
   - `DISCORD_WEBHOOK` = the webhook URL
   - `PING_ROLE_ID` = role ID to ping (optional; Developer Mode → right-click role → Copy Role ID)
4. **Test:** set `last_chapter.txt` to `1200`, then Actions tab → TCB chapter check → Run workflow. It should post ch. 1201 and set the file back to 1201.

## Notes
- Schedule is in the workflow file. GitHub can start scheduled runs a few minutes late.
- GitHub turns off schedules on public repos after 60 days with no commits. The bot commits each time it posts a chapter, so that only matters during a long break; if it happens, just hit "Enable workflow" in the Actions tab.
