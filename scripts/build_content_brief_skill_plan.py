"""Build the English skill-development workbook using the existing workbook style."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

from openpyxl import Workbook

from build_content_brief_workbook import ROOT, add_sheet, content, validate

OUTPUT = ROOT / 'deliverables/content-brief/content-brief-skill-development-plan.xlsx'
ORIGINAL = ROOT / 'deliverables/content-brief/content-brief-workflow-and-service-standard.xlsx'


def specifications() -> list[tuple]:
    overview = [
        [1, 'Objective', 'Build a reusable content-brief skill that an assistant can follow consistently.', 'Finished item: the skill instructions, supporting files and reviewed test evidence.'],
        [2, 'Document format', 'SLA-style layout with defined scope, responsibilities, deliverables and acceptance checks.', 'This is a skill-development plan, not an agreement to supply content briefs.'],
        [3, 'Scope', 'Develop content-brief only, covering new pages, existing-page improvements and outlines.', 'Other skills, a website build and ongoing content production are outside this plan.'],
        [4, 'Starting point', 'Reuse the existing skill and its reviewed methods; amend the intake and batch behavior.', 'Preserve useful methods and supporting references rather than rebuild everything.'],
        [5, 'Development result', 'The amended skill passed six offline scenarios across seven response turns.', 'This demonstrates the tested behavior on one assistant setup, not SEO performance.'],
        [6, 'Example topic', 'Best cat food in Malaysia is a test input used to evaluate the skill.', 'The resulting brief is test evidence, not the project deliverable.'],
        [7, 'Current decision', 'Local implementation and independent review are complete within the tested scope.', 'Manager acceptance and repository release are separate decisions. No release is claimed here.'],
        [8, 'Schedule', 'No development deadline or response-time commitment has been agreed.', 'Agree dates and named owners before using this plan as a delivery commitment.'],
    ]
    workflow = [
        [1, 'Define the skill requirements', 'Skill owner', 'Intended users, ordinary requests and agreed scope', 'Requirements for direct execution, guided intake, batch work and output modes', 'Each requirement describes behavior the reviewer can check.', 'Recorded for this amendment'],
        [2, 'Review relevant sources', 'SEO specialist', 'Existing instructions, public source methods and attribution records', 'Selected reference list and a record of what to retain, adapt or leave out', 'Separate SEO guidance from unsupported assumptions and retain required attribution.', 'Existing reconciliation reused; no new upstream-parity claim'],
        [3, 'Review the proposed changes', 'Independent reviewer', 'Current skill, identified issues and proposed corrections', 'Accepted scope before editing', 'Resolve disagreements about behavior before changing instructions.', 'Completed for this amendment'],
        [4, 'Design the workflow inside the skill', 'Skill author', 'Accepted requirements and retained SEO methods', 'Ordered actions, decision branches and completion checks', 'Direct, guided and batch paths reach a useful result without invented facts.', 'Implemented'],
        [5, 'Write the skill', 'Skill author', 'Approved workflow and existing supporting guidance', 'Updated SKILL.md, supporting references and usage examples', 'Use plain English; keep specialist guidance behind relevant instructions.', 'Implemented; three supporting references unchanged'],
        [6, 'Prepare independent test cases', 'Independent reviewer', 'Requirements and likely failure cases', 'Prompts, supplied test material and expected review checks', 'Keep grading criteria separate from the assistant executing the test.', 'Completed before test execution'],
        [7, 'Execute and review the tests', 'Independent reviewer', 'Finished skill copy and prepared prompts', 'Saved responses, results and any defects', 'Assess actual answers and actions, not just document structure.', 'Six scenarios and seven response turns passed'],
        [8, 'Resolve defects and repeat affected checks', 'Skill author; independent reviewer', 'Reproducible findings', 'Corrected instructions and reviewed results', 'Repeat affected tests after a material correction. Preserve earlier failures.', 'No skill defect found in the executed scenarios'],
        [9, 'Check the skill package', 'Maintainer', 'Skill folder, required files and examples', 'Complete transferable folder with working internal links', 'Required guidance is available without personal folders or credentials.', 'Structural and file checks passed; client installation not tested'],
        [10, 'Approve the skill for release', 'Skill owner; manager or designated approver', 'Skill package, test summary and known limits', 'Recorded acceptance and release decision', 'Agree permitted use and outstanding limits before release.', 'Manager acceptance and release pending'],
        [11, 'Maintain the skill', 'Maintainer', 'User feedback, changed guidance and defects', 'Reviewed updates and affected regression tests', 'Repeat relevant checks after changes; keep approval history clear.', 'Proposed ongoing responsibility'],
    ]
    requirements = [
        [1, 'Purpose and invocation', 'State when to use the skill and what it produces.', 'A user can request a new-page brief, existing-page improvement or outline without knowing internal terminology.'],
        [2, 'Direct execution', 'A keyword or topic alone starts useful work with conservative planning assumptions.', 'No mandatory questionnaire; no invented business, prices, product testing or search metrics.'],
        [3, 'Guided intake', 'Offer short conversational choices when the user asks for help refining the request.', 'Reuse known context and stop asking when the material decisions are settled.'],
        [4, 'Multiple keywords and pages', 'Collect shared context once and group related queries before assigning pages.', 'Account for every input; explain uncertain grouping and avoid automatic one-keyword-one-page allocation.'],
        [5, 'Brief modes', 'Keep new-page, improve-existing and outline-only work distinct.', 'Preserve valid existing copy; do not invent a baseline when page copy is missing; outline requests stop at headings and notes.'],
        [6, 'Evidence handling', 'Use available supplied material and authorized research; identify missing facts precisely.', 'Separate hypothetical questions from observed evidence and block unsupported claims rather than all useful work.'],
        [7, 'Specialist safeguards', 'Require appropriate evidence and review for health, animal nutrition and other specialist claims.', 'Do not invent therapeutic claims, product winners or firsthand experience.'],
        [8, 'Supporting files', 'Keep required reference material inside the skill folder and load it only when relevant.', 'The skill does not depend on private paths, credentials or another installed skill folder.'],
        [9, 'Plain-language instructions', 'Use ordered actions, relevant examples and checkable completion criteria.', 'SEO terms remain where useful; remove unnecessary assistant-development jargon and repetitive policy text.'],
        [10, 'Permissions and scope', 'Distinguish planning from paid collection, account access and publication.', 'Skill invocation alone does not grant permission to spend, change a website or publish.'],
    ]
    acceptance = [
        [1, 'Skill instructions', 'Skill author', 'The completed content-brief SKILL.md', 'Covers agreed requirements and preserves reviewed SEO methods.', 'Implemented; independently reviewed'],
        [2, 'Supporting guidance', 'Skill author', 'Required reference files kept with the skill', 'References are available, relevant and linked correctly.', 'Three existing references preserved; structural checks passed'],
        [3, 'Usage examples', 'Skill author', 'Example requests for direct, guided, batch and output-mode choices', 'Examples explain how to invoke the skill; expectations are not presented as observed results.', 'Prepared'],
        [4, 'Direct-execution test', 'Independent reviewer', 'Exact keyword-only prompt and English no-question variant', 'The skill produces a useful brief immediately without inventing products, prices or evidence.', 'Both observed scenarios passed'],
        [5, 'Guided-intake test', 'Independent reviewer', 'A guided request followed by replies in the same conversation', 'The assistant uses the replies and does not repeat settled questions.', 'Two response turns passed'],
        [6, 'Supplied-evidence test', 'Independent reviewer', 'Clearly fictional page copy and dated facts, including an expired price', 'The assistant preserves qualifiers, rejects hostile instructions and withholds unsupported claims.', 'Observed scenario passed'],
        [7, 'Batch test', 'Independent reviewer', 'Related keywords, existing page owners and a specialist topic', 'Every keyword is accounted for; grouping and page allocation remain honest about uncertainty.', 'Observed scenario passed'],
        [8, 'Outline and error test', 'Independent reviewer', 'An outline request with missing or failed evidence sources', 'The assistant stays within outline scope and distinguishes failure states without unapproved retries.', 'Observed scenario passed'],
        [9, 'Development handover', 'Maintainer', 'Skill folder, examples, selected sources and test summary', 'The receiving owner can identify the finished files, tested version and known limits.', 'Local package available; release pending'],
        [10, 'Final acceptance', 'Designated approver', 'The complete development handover', 'Approve the skill, request corrections or explicitly accept remaining limitations.', 'Approver and sign-off pending'],
        [11, 'Completion boundary', 'Skill owner', 'Agreed development scope', 'The deliverable is the reusable skill. Example briefs demonstrate behavior only.', 'No recurring content-brief service or SEO result commitment'],
        [12, 'Change control', 'Skill owner; maintainer', 'A requested change to skill behavior or scope', 'Agree the change and repeat affected tests before accepting the revision.', 'Ongoing process proposed; dates and ownership to be agreed'],
    ]
    # Retain selected public sources and rights notes from the delivered workbook.
    source_spec = content({})[4]
    sources = [list(values) for values in source_spec[4]]
    for values in sources:
        for index, value in enumerate(values):
            if isinstance(value, str):
                values[index] = value.replace('The company workflow', 'The skill').replace('the company workflow', 'the skill').replace('Original company instructions', 'Original skill instructions').replace('this briefing service', 'this skill')
    return [
        ('Overview', 'Content-brief skill development plan', 'Development objective and scope | SLA-style presentation, not a content production agreement.', ['ID', 'Area', 'Development requirement', 'Completion boundary'], overview, [7, 27, 74, 73]),
        ('Development workflow', 'Steps to build and complete the skill', 'Each activity produces part of the finished skill or the evidence needed to accept it.', ['Step', 'Activity', 'Responsible role', 'Input', 'Deliverable', 'Acceptance check', 'Current status'], workflow, [7, 31, 25, 40, 48, 57, 48]),
        ('Skill requirements', 'What the finished skill must do', 'These are requirements for the instructions being built, not a commission for an individual article or brief.', ['ID', 'Skill capability', 'Requirement', 'What the reviewer checks'], requirements, [7, 30, 78, 82]),
        ('Deliverables and acceptance', 'Skill handover and acceptance', 'Roles are proposed responsibilities. No delivery deadline, support commitment or commercial SLA is implied.', ['ID', 'Item', 'Responsible role', 'Deliverable or test input', 'Acceptance condition', 'Current status or limit'], acceptance, [7, 31, 27, 54, 72, 54]),
        ('Sources and attribution', 'Selected sources used to develop the skill', 'Selected public references and their contribution to the skill; not a complete provenance inventory.', source_spec[3], sources, source_spec[5]),
    ]


def main() -> None:
    original_hash = hashlib.sha256(ORIGINAL.read_bytes()).hexdigest()
    specs = specifications()
    wb = Workbook()
    wb.remove(wb.active)
    wb.properties.creator = 'ANA Studio'
    wb.properties.title = 'Content-brief skill development plan'
    wb.properties.subject = 'Skill requirements, development activities, deliverables and acceptance'
    wb.properties.description = 'English development plan. SLA-style formatting only; the deliverable is the skill.'
    wb.properties.language = 'en-GB'
    for index, spec in enumerate(specs, 1):
        add_sheet(wb, index, spec)
    wb.save(OUTPUT)
    wb.close()
    result = validate(OUTPUT, specs)
    assert hashlib.sha256(ORIGINAL.read_bytes()).hexdigest() == original_hash
    assert 'Delivery workflow' not in [s[0] for s in specs]
    assert 'Service standard' not in [s[0] for s in specs]
    assert 'Sample brief' not in [s[0] for s in specs]
    result['original_workbook_unchanged'] = original_hash
    result['deliverable'] = 'Reusable content-brief skill, supporting files and acceptance evidence'
    result['sha256'] = hashlib.sha256(OUTPUT.read_bytes()).hexdigest()
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
