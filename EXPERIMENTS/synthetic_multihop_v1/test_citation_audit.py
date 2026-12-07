"""Fictional alias diagnostics; production citation parsing is unchanged."""
import citation_audit


def row(response, cited=()):
    return {'response': response, 'shown_sources': [{'number': 1, 'doc': 'a'},
                                                    {'number': 2, 'doc': 'b'}],
            'cited_docs': list(cited), 'reference_docs': ['a', 'b']}


def test_diagnostic_aliases_bind_to_exact_shown_numbers():
    result = citation_audit.inspect(row('First [n1]. Second [n=2].'))
    assert result['alias_in_range'] and result['diagnostic_full_gold']
    assert not result['raw_full_gold']


def test_alias_cannot_supply_a_missing_second_source():
    result = citation_audit.inspect(row('First [n1].'))
    assert result['diagnostic_gold_count'] == 1
    assert not result['diagnostic_full_gold']


def test_out_of_range_and_unrelated_brackets_are_not_valid_citations():
    assert not citation_audit.inspect(row('Claim [n3].'))['alias_in_range']
    result = citation_audit.inspect(row('Claim [an1] [1].', ['a']))
    assert not result['alias_present'] and result['diagnostic_gold_count'] == 1
