import datetime
import os
import textwrap

import yaml

# Configuration for the Sphinx documentation builder.
# All configuration specific to your project should be done in this file.
#
# A complete list of built-in Sphinx configuration values:
# https://www.sphinx-doc.org/en/master/usage/configuration.html
#
# The Sphinx Stack uses the Ulwazi theme:
# https://github.com/canonical/ulwazi

#######################
# Project information #
#######################

# Project name. Ulwazi renders this in the header as the link to the documentation
# home page, so it includes the word "documentation".
project = "Landscape documentation"

# Author name; used in the default copyright statement in the page footer
author = "Canonical Ltd."

# The year in the copyright statement. Ulwazi renders this as "© {copyright} {author}"
# (e.g. "© 2026 Canonical Ltd.") and shows the license on its own line.
copyright = f"{datetime.date.today().year}"

# String appended to the title of individual HTML pages
html_title = project

# Documentation website URL
# NOTE: The Landscape documentation is published at ubuntu.com/landscape/docs, so the
# canonical and Open Graph URLs are set explicitly rather than derived from
# READTHEDOCS_CANONICAL_URL.
ogp_site_url = "https://ubuntu.com/landscape/docs/"

# Preview name of the documentation website
ogp_site_name = project

# Preview image URL
ogp_image = "https://assets.ubuntu.com/v1/cc828679-docs_illustration.svg"

# Product favicon; shown in bookmarks, browser tabs, etc.
# Ulwazi doesn't provide a default favicon, so this keeps the Ubuntu favicon that the
# previous canonical-sphinx theme supplied.
html_favicon = "_static/favicon.png"

# The theme for the HTML output
html_theme = "ulwazi"

# Dictionary of values to pass into every page's template.
html_context = {
    # Community links for the 'Resources' dropdown menu.
    "discourse": "https://discourse.ubuntu.com/c/project/landscape/89",
    "mattermost": "",
    "matrix": "",
    "github_url": "https://github.com/canonical/landscape-documentation",
    # Feedback and edit/view links require a valid `github_url`.
    "feedback": True,
    # Docs branch and location in the repo; used in links for viewing and editing the
    # source files
    "repo_branch": "main",
    "repo_folder": "/docs/",
    # The docs are written in MyST Markdown; used to build the edit and view links on
    # generated pages without a source file
    "default_source_extension": ".md",
    # Brand configuration for the leftmost entry in the banner. This points to the
    # Landscape product page, as the Sphinx Stack guide recommends for projects that
    # have their own product page.
    "logo_title": "Landscape",
    "logo_link_URL": "https://ubuntu.com/landscape",
    "logo_img_URL": "https://assets.ubuntu.com/v1/82818827-CoF_white.svg",
    # License information to be rendered in the footer
    "author": author,
    "license": {
        "name": "Apache-2.0",
        "url": "https://github.com/canonical/landscape-documentation/blob/main/LICENSE",
    },
    # Ulwazi's default tracker settings link points to a missing '#tracker-settings'
    # anchor, which fails WCAG 2.4.1 checks. Use the same markup as ubuntu.com and the
    # previous footer; the cookie banner script handles the click.
    # https://github.com/canonical/ulwazi/issues/235
    "footer": {
        "entries": [
            '<a href="" class="js-revoke-cookie-manager muted-link">'
            "Manage your tracker settings</a>",
        ],
    },
}

#######################
# Sitemap configuration: https://sphinx-sitemap.readthedocs.io/
#######################

# The base URL is set explicitly because the Landscape documentation is served from
# ubuntu.com/landscape/docs (it was changed during the Read the Docs domain migration).
html_baseurl = "https://ubuntu.com/landscape/docs/"

# sphinx-sitemap uses html_baseurl to generate the full URL for each page:
sitemap_url_scheme = "{link}"

# Custom sitemap filename for the ubuntu.com/landscape/docs publishing path:
sitemap_filename = "doc-sitemap.xml"

# Include `lastmod` dates in the sitemap:
sitemap_show_lastmod = True

# Pages excluded from the sitemap:
sitemap_excludes = [
    "404/",
    "genindex/",
    "search/",
]

################################
# Template and asset locations #
################################

html_static_path = ["_static"]

#############
# Redirects #
#############

# Add redirects to the 'redirects.txt' file
# https://sphinxext-rediraffe.readthedocs.io/en/latest/

# To set up redirects in the Read the Docs project dashboard:
# https://docs.readthedocs.io/en/stable/guides/redirects.html

rediraffe_redirects = "redirects.txt"

# Strips '/index.html' from destination URLs when building with 'dirhtml'
rediraffe_dir_only = True


############################
# sphinx-llm configuration #
############################

# This description is included in llms.txt to provide some initial context for the
# product docs.
llms_txt_description = textwrap.dedent(
    """\
    This is the documentation for Landscape, Canonical's systems management tool for
    managing and monitoring Ubuntu deployments across desktops, servers, cloud
    instances, and IoT devices.
    """
)

# Generate an 'llms-full.txt' file containing all of the documentation content
llms_txt_full_build = True

# Suppress warnings from upstream markdown builder
llms_txt_suppress_unknown_node_warnings = True

# The base URL for references built by sphinx-markdown-builder.
if os.environ.get("READTHEDOCS"):
    markdown_http_base = html_baseurl

###########################
# Link checker exceptions #
###########################

# A regex list of URLs that are ignored by 'make linkcheck'
linkcheck_ignore = [
    "http://127.0.0.1:8000",
    "https://github.com/canonical/landscape-documentation/*",
    "https://ubuntu.com/pro/dashboard",
    "https://support.canonical.com/",
    "https://support-portal.canonical.com/",
    "https://www.gnu.org/software/bash/manual/html_node/Shell-Parameter-Expansion.html",
    "https://wiki.ubuntu.com/Membership",
    "https://wiki.postgresql.org/wiki/Tuning_Your_PostgreSQL_Server",
    "https://ubuntu.com/aws#get-in-touch",
    "http://nfs.sourceforge.net/#faq_d2",
    "https://www.hashicorp.com/en/products/vault",
    "https://developer.hashicorp.com/vault/docs/concepts/production-hardening",
    # terraform-docs renders Terraform module `source` strings (git::.../repo//path)
    # as markdown links; these use Terraform's git:: subdirectory syntax, not
    # real URLs, so they 404 when linkcheck fetches them directly.
    r"https://github\.com/canonical/.*-operator\.git//.*",
    r"https?://landscape\.local(/.*)?",
    r"https://bugs\.launchpad\.net/landscape/\+bug/1725282",
]

# A regex list of URLs where anchors are ignored by 'make linkcheck'
linkcheck_anchors_ignore_for_url = [
    r"https://github\.com/.*",
    r"https://ubuntu.com/landscape",
    r"https://portal\.azure\.com/.*",
]

# Give linkcheck multiple tries on failure
linkcheck_retries = 3

########################
# Configuration extras #
########################

# MyST configuration
# NOTE: Ulwazi enables the following MyST extensions when myst_enable_extensions is
# unset:
#   - substitution
#   - deflist
#   - linkify
myst_heading_anchors = 4

# terraform-docs generates tables with `<a name="...">` HTML anchors and
# `[text](#anchor)` links between them; MyST treats these as cross-references
# and warns that the anchor isn't a Sphinx target, so silence that class of
# warning rather than hand-editing generated content.
suppress_warnings = ["myst.xref_missing"]

# Custom Sphinx extensions; see
# https://www.sphinx-doc.org/en/master/usage/extensions/index.html
# NOTE: "ulwazi" must be listed before "sphinx_modern_pdf_style" for the Canonical
# PDF branding to apply.
extensions = [
    "ulwazi",
    "myst_parser",
    "sphinx_copybutton",
    "sphinx_design",
    "sphinx_rerediraffe",
    "sphinxcontrib.jquery",
    "sphinxext.opengraph",
    "sphinx_llm.txt",
    "sphinx_modern_pdf_style",
    "sphinx_roles",
    "sphinxcontrib.cairosvgconverter",
    "sphinx.ext.intersphinx",
    "sphinx_sitemap",
    "sphinxcontrib.mermaid",
]

# Excludes files or directories from processing. The 'reuse' and '_includes'
# directories hold snippet files that are pulled in with MyST '{include}' rather than
# built as standalone pages, so they are excluded from source discovery.
exclude_patterns = [
    "doc-cheat-sheet*",
    ".venv*",
    "_dev",
    "reuse/**",
    "**/_includes/**",
]

# Adds custom CSS files, located remotely or in 'html_static_path'.
# ulwazi.css styles rubrics, which the Ulwazi theme doesn't style. Keep the
# legacy custom.css for cached HTML from before the Ulwazi migration.
html_css_files = [
    "https://assets.ubuntu.com/v1/d86746ef-cookie_banner.css",
    "ulwazi.css",
]

# Adds custom JavaScript files, located remotely or in 'html_static_path'.
# overwrite_links.js rewrites the Read the Docs-hosted domain to the published
# ubuntu.com/landscape/docs domain in the header and Read the Docs flyout.
html_js_files = [
    "https://assets.ubuntu.com/v1/287a5e8f-bundle.js",
    "overwrite_links.js",
]

# Don't publish copies of the source files under '_sources'. Nothing links to them
# (the view and edit links point to GitHub), and the previous canonical-sphinx theme
# disabled them too.
html_copy_source = False
html_show_sourcelink = False

# Project slug; used by Ulwazi to prefix the links on the 404 page.
slug = "landscape/docs"

# Read the Docs pull request previews are served from the root of their own domain,
# not under the slug, so the slug prefix breaks the 404 page's styles and links there.
# Use the preview's own path instead; other builds keep Ulwazi's slug-based prefix.
# Remove this once the stack uses an Ulwazi release that includes the fix:
# https://github.com/canonical/ulwazi/pull/226
if os.environ.get("READTHEDOCS_VERSION_TYPE") == "external":
    _preview_path = os.environ.get("READTHEDOCS_CANONICAL_URL", "").split("/")[3:]
    _preview_path = "/".join(segment for segment in _preview_path if segment)
    notfound_urls_prefix = f"/{_preview_path}/" if _preview_path else "/"

# Apply modern PDF styling and configuration
set_modern_pdf_config = True

# Specifies a reST snippet to be prepended to each .rst file
# This defines a :center: role that centers table cell content.
# This defines a :h2: role that styles content for use with PDF generation.
rst_prolog = """
.. role:: center
   :class: align-center
.. role:: h2
    :class: hclass2
.. role:: woke-ignore
    :class: woke-ignore
.. role:: vale-ignore
    :class: vale-ignore
"""

# Configuration for Intersphinx projects
#
# intersphinx_mapping = {
#     "snap": ("https://snapcraft.io/docs/", None),
# }

#####################
# MyST substitutions #
#####################

# Landscape-specific: load global MyST text substitutions from reuse/substitutions.yaml
# so shared values can be reused across documentation pages.
if os.path.exists("./reuse/substitutions.yaml"):
    with open("./reuse/substitutions.yaml", "r") as fd:
        myst_substitutions = yaml.safe_load(fd.read())

#########################
# Canonical URL fix-up #
#########################

# With the dirhtml builder, Sphinx versions earlier than 8.1 generate canonical URLs
# that end in '.html', which don't exist on the published site. Furo corrected this,
# but Ulwazi doesn't yet, so set the canonical URL to the page's directory URL.
# Remove this once the stack uses Sphinx 8.1 or later, or Ulwazi includes the fix:
# https://github.com/canonical/sphinx-stack/issues/657
# https://github.com/canonical/ulwazi/pull/233
def fix_dirhtml_canonical_url(app, pagename, templatename, context, doctree):
    if app.builder.name == "dirhtml" and app.config.html_baseurl:
        context["pageurl"] = app.config.html_baseurl + app.builder.get_target_uri(
            pagename
        )


def setup(app):
    app.connect("html-page-context", fix_dirhtml_canonical_url, priority=900)
