"""Newsletter links and click tracking.

In issue HTML a tracked link is written href="{{T:<id>}}". fill() points it at the
Apps Script tracker (tracking/deploy-url.txt) when that file exists, otherwise
straight at the destination, so an issue always builds with working links.
The ids and destinations must match the "links" tab of the tracking sheet.
"""
import re
from pathlib import Path

HERE = Path(__file__).parent
_assets = HERE.parent / "assets-url.txt"
DOCS = (_assets.read_text().strip() if _assets.exists() else
        "https://raw.githubusercontent.com/akurgana-ctrl/project-2/newsletter-template/newsletter/") + "docs/"
LINKS = {
    "letter": DOCS + "tzalashim-letter-2026-09-07.pdf",
    "conf_video": "https://youtu.be/KvCN84yzbXA",
    "conf_booklet": DOCS + "knesset-26-booklet.pdf",
    "bill_selfdef": DOCS + "bill-self-defense.pdf",
    "bill_med": DOCS + "bill-medicine.pdf",
    "bill_net": DOCS + "bill-online-responsibility.pdf",
    "tz_position": DOCS + "tzalashim-position-yedidi.pdf",
    "ohana_sms": "https://activism.mashma.net/ohana/",
    "bill_wound": DOCS + "bill-combat-wound.pdf",
    "wound_reel": "https://www.instagram.com/reel/DfpOJNRhgu0/",
    "knesset_watch_form": "https://forms.gle/p5vjr56T6hsz3QFKA",
    "kan11_article": "https://www.israelhayom.co.il/israelnow/article/21923843",
    "shdula_video": "https://akurgana-ctrl.github.io/project-2/video/shdula/",
    "shalev_letter": "https://raw.githubusercontent.com/akurgana-ctrl/project-2/newsletter-template/newsletter/docs/letter-shalev-2026-11-17.pdf",
    "yatush_video": "https://youtu.be/szdhU_tVtHA",
    "arms_video": "https://akurgana-ctrl.github.io/project-2/video/arms-smuggling/",
    "golan_petition": "https://action.mashma.net/bg/nl1",
    "legal_dept": "https://activism.mashma.net/join-lawyers/",
    "letter_kan11": "https://activism.mashma.net/assets/letters/01-kan-11.pdf",
    "letter_golan": "https://activism.mashma.net/assets/letters/02-golan-protests.pdf",
    "letter_selective": "https://activism.mashma.net/assets/letters/03-selective-enforcement.pdf",
    "letter_id_tags": "https://activism.mashma.net/assets/letters/08-police-id-tags.pdf",
    "letter_culture_dg": "https://activism.mashma.net/assets/letters/11-culture-dg-appointment.pdf",
    "letter_agri_dg": "https://activism.mashma.net/assets/letters/12-agriculture-dg-appointment.pdf",
    "letter_shalo": "https://activism.mashma.net/assets/letters/13-mk-shalo-citizenship.pdf",
    "conf_form": "https://forms.gle/9UpiybrvSGsc9FVAA",
    "moked": "https://action.mashma.net/moked",
    "moked_call": "tel:0733679000",
    "moked_truma": "https://action.mashma.net/moked-truma",
    "shdulat_haneshek_video": "https://akurgana-ctrl.github.io/project-2/video/shdulat-haneshek/",
    "police_carousel": "https://www.instagram.com/p/DgcuFVsjXw-/",
    "position_five_year": "https://raw.githubusercontent.com/akurgana-ctrl/project-2/newsletter-template/newsletter/docs/position-five-year-plan.pdf",
    "poll_unity": "https://activism.mashma.net/polls/unity-or-minority/",
    "new_site": "https://activism.mashma.net/",
    "c14_shdula": "https://www.c14.co.il/article/1834421",
    "conf_register": "https://wa.me/972542087211?text=%D7%A9%D7%9C%D7%95%D7%9D%2C%20%D7%90%D7%A0%D7%99%20%D7%A8%D7%95%D7%A6%D7%94%20%D7%9C%D7%94%D7%99%D7%A8%D7%A9%D7%9D%20%D7%9C%D7%9B%D7%A0%D7%A1%20%D7%94%D7%90%D7%96%D7%A8%D7%97%20%D7%94%D7%97%D7%9E%D7%95%D7%A9%20%D7%91%D7%9B%D7%A0%D7%A1%D7%AA%20%D7%91-12.1.%20%D7%A9%D7%9D%20%D7%9E%D7%9C%D7%90%3A",
    "position_judiciary": "https://raw.githubusercontent.com/akurgana-ctrl/project-2/newsletter-template/newsletter/docs/position-judiciary.pdf",
    "position_media": "https://raw.githubusercontent.com/akurgana-ctrl/project-2/newsletter-template/newsletter/docs/position-media.pdf",
    "andrey_page": "https://activism.mashma.net/andrei-x",
    "andrey_video": "https://activism.mashma.net/andrei-x/assets/andrei.mp4",
    "noga_video": "https://activism.mashma.net/hakika/assets/noga.mp4",
    "ohana_page": "https://activism.mashma.net/hakika",
    "kanfo_episode": "https://youtu.be/UJh6zniXEnw",
    "debate_video": "https://youtu.be/yFkOOdQ4UXw",
    "pesin_data": "https://www.michaelpesin.com/projects/twenty-fifth-knesset",
    "podcast_channel": "https://www.youtube.com/@AlHamashmaut?sub_confirmation=1",
    "join_group": "https://chat.whatsapp.com/Cxw30pP21S34YVVI3dAeJi?s=cl&p=i&iam=2",
    "podcast_img": "https://youtu.be/ZpHFRbkM4fM",
    "podcast_btn": "https://youtu.be/ZpHFRbkM4fM",
    "updates_group": "https://chat.whatsapp.com/BYfqjCBe5pzHtWZ1tzIb83",
    "instagram": "https://www.instagram.com/koachhitarvut/",
    "x": "https://x.com/koach_hitarvut",
}


def tracker_url():
    f = HERE / "deploy-url.txt"
    return f.read_text().strip() if f.exists() else ""


def fill(html, issue=0, direct=False):
    """direct=True links straight to the destination, for senders that count clicks themselves (Mailchimp)."""
    base = "" if direct else tracker_url()

    def sub(m):
        key = m.group(1)
        if key not in LINKS:
            raise SystemExit("unknown link id: %s (add it to tracking/links.py and the sheet)" % key)
        if not base:
            return LINKS[key]
        return base + "?l=" + key + ("&i=%d" % issue if issue else "")

    return re.sub(r"\{\{T:([a-z0-9_]+)\}\}", sub, html)


def pixel(issue):
    """The open-tracking image for the email, or nothing while the tracker is not deployed."""
    base = tracker_url()
    if not base:
        return ""
    return ('<img src="%s?o=%d" width="1" height="1" alt="" '
            'style="display:block;width:1px;height:1px;border:0;overflow:hidden;">' % (base, issue))
