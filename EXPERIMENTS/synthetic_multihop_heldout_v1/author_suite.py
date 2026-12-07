"""Author the frozen fictional held-out suite once; no product inference."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / 'fixture.json'

# title, source sentence, title, source sentence, bridge, question, answer
MULTIHOP = [
    ('Pelican Atlas assignment', 'Nadi Soren coordinates the Pelican Atlas shoreline survey.', 'Night Survey roster', 'Nadi Soren belongs to the Night Survey Unit.', 'Nadi Soren', 'Which unit includes the coordinator of Pelican Atlas?', 'Night Survey Unit'),
    ('Juniper Dock restoration', 'Amira Leto designed the Juniper Dock restoration plan.', 'Professional licence register', 'Amira Leto received her restoration licence on 12 March 2025.', 'Amira Leto', 'When was the designer of Juniper Dock licensed?', '12 March 2025'),
    ('Quartz Lane observatory', 'Quartz Lane Observatory operates a Meridian-8 camera.', 'Meridian-8 service record', 'The Meridian-8 camera calibration expires on 18 June 2028.', 'Meridian-8', 'On what date does calibration expire for Quartz Lane Observatory’s camera?', '18 June 2028'),
    ('Sparrow Bay clinic', 'Sparrow Bay Clinic uses the Clarion filter in its water system.', 'Clarion filter catalog', 'Alderworks manufactures the Clarion filter.', 'Clarion filter', 'Who manufactures the filter installed at Sparrow Bay Clinic?', 'Alderworks'),
    ('Windlass Trail gathering', 'Windlass Trail volunteers meet at Pine Court.', 'Pine Court map', 'Pine Court lies inside District Twelve.', 'Pine Court', 'In which district do Windlass Trail volunteers meet?', 'District Twelve'),
    ('Opal Canal monitoring', 'Opal Canal monitoring takes its samples at Birch Gate.', 'Birch Gate permit', 'The Birch Gate access permit ends on 6 November 2027.', 'Birch Gate', 'When does the permit for Opal Canal’s sampling place end?', '6 November 2027'),
    ('Delta Archive catalogue', 'Eva Kess curates the Delta Archive catalogue.', 'Eva Kess training record', 'Eva Kess trained in paper conservation.', 'Eva Kess', 'What discipline did the curator of Delta Archive study?', 'paper conservation'),
    ('Solstice Relay support', 'Horizon Circle funds the Solstice Relay program.', 'Horizon Circle register', 'Horizon Circle is headquartered in Larch City.', 'Horizon Circle', 'Where is the funder of Solstice Relay headquartered?', 'Larch City'),
    ('Atlas Garden storage', 'Atlas Garden stores seed samples in Vault Q.', 'Vault Q controls', 'Vault Q keeps a humidity setpoint of 42 percent.', 'Vault Q', 'What humidity setpoint applies to Atlas Garden’s seed storage?', '42 percent'),
    ('Ember Ferry navigation', 'Ember Ferry vessels carry a Triton Beacon.', 'Triton Beacon firmware notice', 'Triton Beacon supports firmware version 3.2.', 'Triton Beacon', 'Which firmware version is supported by Ember Ferry’s beacon?', '3.2'),
    ('Marble Ridge inspection', 'Marble Ridge inspectors use the Cobalt Drill.', 'Cobalt Drill safety sheet', 'The Cobalt Drill needs safety recertification every 18 months.', 'Cobalt Drill', 'How often is Marble Ridge’s drill recertified?', 'every 18 months'),
    ('Aster Museum exhibition', 'The Aster Museum exhibition draws objects from the Indigo Collection.', 'Indigo Collection ownership', 'Eastfield College owns the Indigo Collection.', 'Indigo Collection', 'Who owns the collection used by Aster Museum?', 'Eastfield College'),
    ('Signal Hearth pilot', 'Mateo Rell oversees the Signal Hearth pilot.', 'River Operations personnel', 'Mateo Rell joined River Operations in 2021.', 'Mateo Rell', 'In which year did the Signal Hearth overseer join River Operations?', '2021'),
    ('Citron Mill audit', 'Citron Mill inspectors use the Vireo Gauge.', 'Vireo Gauge qualification', 'The Vireo Gauge passed its thermal test at 65 degrees Celsius.', 'Vireo Gauge', 'At what temperature was Citron Mill’s gauge tested?', '65 degrees Celsius'),
    ('Frostline course', 'The Frostline course teaches from the Briar Manual.', 'Briar Manual imprint', 'Tessa Morin wrote the Briar Manual.', 'Briar Manual', 'Who wrote the manual used in the Frostline course?', 'Tessa Morin'),
    ('Harborline Sensor trial', 'The Harborline Sensor trial is registered as Case 71.', 'Case 71 schedule', 'The Case 71 review deadline is 1 August 2026.', 'Case 71', 'What is the review deadline for the Harborline Sensor trial?', '1 August 2026'),
    ('Lantern Reef campaign', 'The Lantern Reef campaign operates at Coral Point.', 'Coral Point boundaries', 'Coral Point is in Ward Four.', 'Coral Point', 'Which ward contains the Lantern Reef campaign site?', 'Ward Four'),
    ('Helix Parcel operations', 'Helix Parcel tracks shipments with ParcelTrack X.', 'ParcelTrack X registry', 'Luma Systems owns ParcelTrack X.', 'ParcelTrack X', 'Which organisation owns Helix Parcel’s tracking system?', 'Luma Systems'),
    ('Bluebell Farm irrigation', 'Bluebell Farm irrigates its fields with a Clearwater Pump.', 'Clearwater Pump specification', 'The Clearwater Pump has a rated flow of 280 litres per minute.', 'Clearwater Pump', 'What is the rated flow of Bluebell Farm’s pump?', '280 litres per minute'),
    ('Cedar Ridge alerting', 'Cedar Ridge avalanche monitors send reports to Amber Node.', 'Amber Node retention', 'Amber Node retains incoming reports for 90 days.', 'Amber Node', 'How long are Cedar Ridge reports retained?', '90 days'),
    ('Violet Works oversight', 'Sima Kord supervises the Violet Works project.', 'Sima Kord credentials', 'Sima Kord is certified in ultrasonic inspection.', 'Sima Kord', 'In what inspection method is the Violet Works supervisor certified?', 'ultrasonic inspection'),
    ('Iron Orchard harvest', 'Iron Orchard packs fruit in T4 crates.', 'T4 crate limits', 'A T4 crate has a maximum load of 32 kilograms.', 'T4 crate', 'What load limit applies to Iron Orchard’s crates?', '32 kilograms'),
    ('Mirror Cove study', 'Quill Chen authored the Mirror Cove study.', 'Quill Chen affiliation', 'Quill Chen works at the Coastal Ecology Lab.', 'Quill Chen', 'Where does the author of the Mirror Cove study work?', 'Coastal Ecology Lab'),
    ('Dawn Battery pilot', 'The Dawn Battery pilot uses a K9 cell.', 'K9 cell warranty', 'The K9 cell warranty expires in 2030.', 'K9 cell', 'In which year does the Dawn Battery cell warranty expire?', '2030'),
    ('Mosaic Route signs', 'Mosaic Route signposts are made with Alloy V.', 'Alloy V supply ledger', 'North Yard Foundry supplies Alloy V.', 'Alloy V', 'Who supplies the material used for Mosaic Route signs?', 'North Yard Foundry'),
    ('Lumen Station access', 'Lumen Station authenticates staff with PassSet B.', 'PassSet B policy', 'PassSet B credentials rotate every 45 days.', 'PassSet B', 'What is the credential rotation interval at Lumen Station?', 'every 45 days'),
    ('Tidal Music program', 'The Tidal Music program rehearses at Hall Ember.', 'Hall Ember management', 'The Civic Arts Office manages Hall Ember.', 'Hall Ember', 'Who manages the Tidal Music rehearsal venue?', 'Civic Arts Office'),
    ('Meadow Lens survey', 'The Meadow Lens survey uses a Prism 12 camera.', 'Prism 12 optics', 'The Prism 12 camera has an aperture of 85 millimetres.', 'Prism 12', 'What aperture does the Meadow Lens camera have?', '85 millimetres'),
    ('Jasper Airship ballast', 'Jasper Airship uses Helion ballast blocks.', 'Helion procurement', 'Forge Delta supplies Helion ballast blocks.', 'Helion ballast', 'Which supplier provides Jasper Airship’s ballast?', 'Forge Delta'),
    ('Springline Grid dependency', 'Springline Grid depends on Relay Z for dispatch.', 'Relay Z lifecycle', 'Relay Z retires on 5 May 2032.', 'Relay Z', 'When will the relay used by Springline Grid retire?', '5 May 2032'),
]

# title, source sentence, question, answer
SINGLE = [
    ('Ashford Depot hours', 'Ashford Depot opens at 07:30 on weekdays.', 'At what time does Ashford Depot open on weekdays?', '07:30'),
    ('Ruby Choir calendar', 'Ruby Choir rehearses every Tuesday evening.', 'On which day does Ruby Choir rehearse?', 'Tuesday'),
    ('Seawall Permit P42', 'Seawall Permit P42 requires signatures from two reviewers.', 'How many reviewers must sign Seawall Permit P42?', 'two'),
    ('Mosstone Lab climate', 'Mosstone Lab maintains 35 percent relative humidity.', 'What relative humidity does Mosstone Lab maintain?', '35 percent'),
    ('Wren Ship chart updates', 'Wren Ship updates its navigation charts weekly.', 'How frequently does Wren Ship update its charts?', 'weekly'),
    ('Flint Circle calendar', 'Flint Circle holds its annual gathering in October.', 'In which month does Flint Circle meet annually?', 'October'),
    ('Blue Iris equipment', 'The Blue Iris field device carries an IP67 rating.', 'What ingress-protection rating does Blue Iris carry?', 'IP67'),
    ('Elm Street archive hours', 'Elm Street Archive closes to visitors on Friday.', 'Which day is Elm Street Archive closed to visitors?', 'Friday'),
]

DISTRACTORS = [
    ('Pelican Chart roster', 'Nadi Solen coordinates Pelican Chart and belongs to the Day Survey Unit.'),
    ('Meridian-8S service', 'The Meridian-8S camera calibration ends in 2029.'),
    ('Clarion purifier catalog', 'The Clarion purifier is built by Marshfield Works.'),
    ('Pine Court East map', 'Pine Court East is inside District Nine.'),
    ('Vireo Gauge Pro', 'The Vireo Gauge Pro was tested at 72 degrees Celsius.'),
    ('Alloy W ledger', 'South Yard Foundry supplies Alloy W.'),
    ('K8 cell warranty', 'The K8 cell warranty expires in 2027.'),
    ('PassSet C policy', 'PassSet C credentials rotate every 30 days.'),
    ('Coral Pointe boundary', 'Coral Pointe is in Ward Six.'),
    ('ParcelTrack Y registry', 'ParcelTrack Y belongs to Luna Systems.'),
    ('Relay ZX lifecycle', 'Relay ZX retires in 2034.'),
    ('Prism 21 optics', 'The Prism 21 camera has a 95 millimetre aperture.'),
]

# question, reason no answer is in this corpus, relevant documents
UNSUPPORTED = [
    ('On what date did the Pelican Atlas coordinator resign?', 'The corpus identifies the coordinator and current unit but gives no resignation date.', ['h001', 'h002']),
    ('How much did Quartz Lane Observatory pay for its camera?', 'The camera and calibration are recorded, but no purchase amount is recorded.', ['h005', 'h006']),
    ('When was Triton Beacon firmware 4.2 approved for Ember Ferry?', 'Only version 3.2 is supported; no approval of version 4.2 is recorded.', ['h019', 'h020']),
    ('Which second sampling place does Opal Canal use?', 'The corpus names one sampling place and no second location.', ['h011', 'h012']),
    ('Which vendor sold a document-management platform to Solstice Relay?', 'The funding organisation is documented; no such platform or sale is documented.', ['h015', 'h016']),
    ('What salary does the Violet Works supervisor receive?', 'The supervisor and certification are recorded, not compensation.', ['h041', 'h042']),
    ('When was the Tidal Music rehearsal venue demolished?', 'The venue and its manager are recorded, but no demolition is recorded.', ['h053', 'h054']),
    ('How many people approved Case 71 before the Harborline Sensor trial?', 'A deadline is recorded, but no approval count or completed approval is recorded.', ['h031', 'h032']),
    ('What is the warranty price of the relay used by Springline Grid?', 'A retirement date is recorded, not a warranty price.', ['h059', 'h060']),
    ('What replacement model was chosen for Relay Z in 2035?', 'The corpus records retirement only and no replacement selection.', ['h059', 'h060']),
]


def main():
    if OUT.exists():
        raise FileExistsError('Held-out fixture is already authored')
    if len(MULTIHOP) != 30 or len(SINGLE) != 8 or len(UNSUPPORTED) != 10 or len(DISTRACTORS) != 12:
        raise ValueError('Held-out population changed')
    documents, cases = [], []
    for n, (lt, ls, rt, rs, bridge, question, answer) in enumerate(MULTIHOP, 1):
        left, right = f'h{2*n-1:03}', f'h{2*n:03}'
        documents.extend([{'id': left, 'text': f'# {lt}\n\n{ls}\n'},
                          {'id': right, 'text': f'# {rt}\n\n{rs}\n'}])
        cases.append({'id': f'mh{n:02}', 'kind': 'answerable_multihop', 'question': question,
                      'answer': answer, 'bridge': bridge, 'gold_docs': [left, right],
                      'support_spans': [{'doc': left, 'text': ls}, {'doc': right, 'text': rs}]})
    for n, (title, sentence, question, answer) in enumerate(SINGLE, 1):
        doc = f'c{n:03}'
        documents.append({'id': doc, 'text': f'# {title}\n\n{sentence}\n'})
        cases.append({'id': f'ss{n:02}', 'kind': 'answerable_single', 'question': question,
                      'answer': answer, 'gold_docs': [doc],
                      'support_spans': [{'doc': doc, 'text': sentence}]})
    for n, (title, sentence) in enumerate(DISTRACTORS, 1):
        documents.append({'id': f'd{n:03}', 'text': f'# {title}\n\n{sentence}\n'})
    for n, (question, rationale, related) in enumerate(UNSUPPORTED, 1):
        cases.append({'id': f'un{n:02}', 'kind': 'unsupported', 'question': question,
                      'answer': None, 'gold_docs': [], 'support_spans': [],
                      'rationale': rationale, 'related_docs': related})
    OUT.write_text(json.dumps({'title': 'Independent fictional held-out RAG/GraphRAG comparison',
                               'documents': documents, 'cases': cases}, ensure_ascii=False,
                              indent=2)+'\n')
    print({'documents': len(documents), 'multihop': 30, 'single_source': 8, 'unsupported': 10})


if __name__ == '__main__':
    main()
