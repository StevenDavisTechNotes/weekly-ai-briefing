from pathlib import Path
from typing import TYPE_CHECKING, Literal

if TYPE_CHECKING:
    from anthropic.types import ToolUnionParam

# --- Editions on disk ---
EDITIONS_FOLDER = Path("editions")
MARKDOWN_FOLDER = EDITIONS_FOLDER / "markdown_format"
MP3_FOLDER = EDITIONS_FOLDER / "mp3_format"
BLOGGER_FOLDER = EDITIONS_FOLDER / "blogger_format"
HTML_FOLDER = EDITIONS_FOLDER / "html_format"
REPO_ROOT = Path(__file__).resolve().parents[2]  # commands run from here, so the relative folders resolve under it
PROMPT_FOLDER = REPO_ROOT / "prompts"
STATE_FOLDER = Path("state")  # the mutable briefing state: current model, state table, per-run files
SOURCE_CACHE_FOLDER = Path("source_document_cache")  # copies of the sources phase A read, one folder per date
SCRATCH_FOLDER = Path("tmp")  # agent sessions' scripts and temporary files, one folder per session; gitignored
RUNS_FOLDER = STATE_FOLDER / "runs"  # one folder per edition date: fact sheet, verification, change log
EVIDENCE_FOLDER = STATE_FOLDER / "evidence"  # the evidence ledger: what each edition's facts say about each claim
HISTORY_DB = STATE_FOLDER / "history.sqlite"  # search index of the editions; derived, gitignored, rebuilt by `reindex`
PRONOUNCER_LEXICON = STATE_FOLDER / "pronouncers.md"  # one IPA per name, reused by every edition
SOURCE_CACHE_KEEP = 2  # publishing deletes all but this many of the newest date folders
TEMPLATE_FOLDER = Path(__file__).resolve().parent / "rendering" / "html_templates"
BRIEFING_PATTERN = r"(\d{4}-\d{2}-\d{2})-claude\.md"
STATEMENT_OF_INTENT = "statement_of_intent.md"
EDITION_PREFIX = "ai-outlook-briefing-"  # an edition's mp3 folder and GitHub release tag: <prefix><date>

# --- Briefing generation (generation/phases.py) ---
type Effort = Literal["low", "medium", "high", "xhigh", "max"]
# Model and effort for each phase. prompts/manual_trigger.md and .omp/agents/ repeat them; `preflight` and the tests
# check that they agree.
PHASE_MODELS: dict[str, tuple[str, Effort]] = {
    "A": ("claude-sonnet-5-6", "high"),
    "B": ("claude-opus-5-6", "high"),
    "C": ("claude-opus-5-6", "high"),
    "D": ("claude-sonnet-5-6", "high"),
    "E": ("claude-opus-5-6", "high"),  # the debrief, only in the harness; `generate` stops after D
}
TRIGGER_PROMPT = Path("prompts/manual_trigger.md")
OMP_AGENT_FOLDER = Path(".omp/agents")
OMP_SESSION_FOLDER = Path.home() / ".omp" / "agent" / "sessions"  # one folder per project
OMP_SEARCH_PROVIDER = "parallel"  # what should answer a run's web searches; `preflight` warns if it does not
OMP_AGENTS: dict[str, str] = {  # the agent that runs each phase in the omp harness
    "A": "briefing-a-research",
    "B": "briefing-b-verification",
    "C": "briefing-c-model-update",
    "D": "briefing-d-writing",
    "E": "briefing-e-debrief",
}
# Helpers on their own model in omp, apart from the phase's own agent: label, agent, model, effort. Phase B's slice
# verifiers check facts; its agent in OMP_AGENTS is the lead, and also does second sources and the edition check.
OMP_HELPERS: tuple[tuple[str, str, str, Effort], ...] = (
    ("B verifiers", "briefing-b-verifier", "claude-sonnet-5-6", "high"),
)
MAX_TOKENS: int = 128000
MAX_CONTINUATIONS: int = 10  # per request: pause_turn resumes + max_tokens continues
# Each phase is one long streamed call, so a dropped connection or an
# overloaded API would otherwise discard all the work done so far in it.
STREAM_RETRIES: int = 4
STREAM_RETRY_BASE_SECONDS: int = 30
TRANSIENT_ERROR_TYPES = {"overloaded_error", "api_error", "rate_limit_error"}

# Research (phase A) searches the preceding week and reads what it finds; verification (phase B) re-reads each
# cited source and may search for a second one. The model update and writing phases use no tools.
RESEARCH_TOOLS: list[ToolUnionParam] = [
    {"type": "web_search_20260318", "name": "web_search"},
    {"type": "web_fetch_20260209", "name": "web_fetch"},
]
VERIFICATION_TOOLS: list[ToolUnionParam] = RESEARCH_TOOLS

# --- Blogger export (publishing/blogger.py) ---
AUTHOR = "Steven Davis"
LABEL = "Weekly AI Briefing"
POST_TITLE = "AI Off-Consensus: The Entropy Brief"
STATEMENT_TITLE = "Statement of Intent"

# --- GitHub publishing (publishing/) ---
GITHUB_REPO = "StevenDavisTechNotes/weekly-ai-briefing"
SITE_INDEX = Path("index.html")  # GitHub Pages serves the repository root
SITE_URL = "https://stevendavistechnotes.github.io/weekly-ai-briefing/"

# --- Email briefing ---
# Each "## " heading starts a section that is voiced and linked on its own.
SECTION_HEADING = r"^(##[ \t].*)$"  # compiled with re.MULTILINE
# Sections shown as text only: for reference not worth hearing.
TEXT_ONLY_SECTIONS = {"source notes and attribution"}  # compared against the lowercased title

SENDER_EMAIL = "stevendavisma@gmail.com"
RECIPIENTS = [SENDER_EMAIL]
SMTP_HOST = "smtp.gmail.com"
SMTP_PORT = 465
IMAP_HOST = "imap.gmail.com"
# Gmail files the sent copy a moment after SMTP accepts the message.
SENT_COPY_ATTEMPTS = 10
SENT_COPY_DELAY_SECONDS = 2

# Kokoro model files are not in git; README.md says how to download them.
MODEL_PATH = Path("models/kokoro-v1.0.fp16.onnx")
VOICES_PATH = Path("models/voices-v1.0.bin")
VOICE = "af_heart"
SENTENCE_PAUSE_SECONDS = 0.25  # each sentence is voiced on its own, so a failed one can be voiced again
PARAGRAPH_PAUSE_SECONDS = 0.4

MP3_BITRATE_KBPS = 48  # mono speech
