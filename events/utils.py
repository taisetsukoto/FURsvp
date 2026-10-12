import os
import re
import subprocess
from html import unescape

from django.utils.html import strip_tags

RSVP_LOCK_MESSAGE = 'RSVPs are locked because this event has started.'

_BLOCK_BREAK = re.compile(
    r'</(?:p|div|h[1-6]|li|tr|blockquote|section|article)>|<br\s*/?>',
    re.IGNORECASE,
)


def description_to_plain(value):
    """Turn description-editor HTML into text.

    TinyMCE and the Android editor store curly quotes and apostrophes as
    entities (`&rsquo;`, `&#8217;`). Tag stripping alone leaves those visible.
    """
    if not value:
        return ''
    text = _BLOCK_BREAK.sub('\n', value)
    text = strip_tags(text)
    previous = None
    while previous != text:
        previous = text
        text = unescape(text)
    text = text.replace('\xa0', ' ').replace('\u200b', '')
    lines = [re.sub(r'[ \t]+', ' ', line).strip() for line in text.splitlines()]
    return re.sub(r'\n{3,}', '\n\n', '\n'.join(lines)).strip()


def rsvp_signup_block_message(event):
    """Why a new RSVP cannot be created."""
    if event.status != 'active':
        return 'RSVPs are locked because this event has been cancelled.'
    if event.has_started():
        return RSVP_LOCK_MESSAGE
    close = getattr(event, 'rsvp_close_date', None)
    if close:
        label = f"{close.strftime('%b')} {close.day}, {close.year}"
        return f'RSVPs closed on {label}.'
    return 'RSVPs are closed for this event.'

def get_git_version():
    """
    Get the current git version information.
    Returns:
        dict: Dictionary containing git version information or None if error
    """
    try:
        # Get the git repository root directory
        git_root = subprocess.check_output(
            ['git', 'rev-parse', '--show-toplevel'],
            cwd=os.getcwd(),
            stderr=subprocess.PIPE,
            universal_newlines=True
        ).strip()
        
        # Get the current commit hash
        commit_hash = subprocess.check_output(
            ['git', 'rev-parse', '--short', 'HEAD'],
            cwd=git_root,
            stderr=subprocess.PIPE,
            universal_newlines=True
        ).strip()
        
        # Get the current branch name
        branch_name = subprocess.check_output(
            ['git', 'rev-parse', '--abbrev-ref', 'HEAD'],
            cwd=git_root,
            stderr=subprocess.PIPE,
            universal_newlines=True
        ).strip()
        
        # Get the latest tag if available
        try:
            latest_tag = subprocess.check_output(
                ['git', 'describe', '--tags', '--abbrev=0'],
                cwd=git_root,
                stderr=subprocess.PIPE,
                universal_newlines=True
            ).strip()
        except subprocess.CalledProcessError:
            latest_tag = None
        
        # Check if there are uncommitted changes
        try:
            subprocess.check_output(
                ['git', 'diff-index', '--quiet', 'HEAD', '--'],
                cwd=git_root,
                stderr=subprocess.PIPE
            )
            has_uncommitted = False
        except subprocess.CalledProcessError:
            has_uncommitted = True
        
        return {
            'commit_hash': commit_hash,
            'branch_name': branch_name,
            'latest_tag': latest_tag,
            'has_uncommitted': has_uncommitted
        }
        
    except (subprocess.CalledProcessError, FileNotFoundError, Exception):
        # Return None if git is not available or there's an error
        return None 