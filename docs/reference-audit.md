# Manuscript reference audit

The [29-page manuscript](../research/rt-transition/paper/rt-transition.pdf) contains **44 external link annotations**, 40 distinct URIs and 36 request URLs after removing page fragments. These counts differ because some PDF links span lines, recur in multiple sections or point to different pages of the same article. They are not counts of publications.

On 27 December 2026, unauthenticated GET requests followed redirects for all 36 URLs. All 24 arXiv destinations, the [strip-potential preprint](https://hexagonmath.org/pdf/2611.00174v1) and seven DOI destinations returned HTTP 200. Four DOI redirects reached a publisher host that returned HTTP 503, including on retry over HTTPS. Crossref returned matching title and author records for all four. The original links remain in the PDF.

| Manuscript page | DOI with inaccessible publisher page | Alternate source or record |
|---|---|---|
| 4 | `10.1007/BF02787889` | [Reeh and Schlieder, 1961, metadata](https://api.crossref.org/works/10.1007/BF02787889) |
| 4 | `10.1007/BF02096738` | [Brunetti, Guido and Longo, 1993](https://arxiv.org/abs/funct-an/9302008) |
| 4 | `10.1007/s00220-006-0127-9` | [Buchholz, D’Antoni and Longo, journal volume 270, 2007](https://arxiv.org/abs/math-ph/0603083) |
| 29 | `10.1007/s00029-010-0017-z` | [Drinfeld, Gelaki, Nikshych and Ostrik, Proposition 2.41](https://arxiv.org/pdf/0906.0620#page=18) |

## Locator notes

All nine distinct page fragments land on the indicated result or on one result in a cited group in the PDFs checked. A viewer may ignore the fragment.

- Hiai's [Theorem 6.6](https://arxiv.org/pdf/2004.02383#page=56) and [Proposition 12.6](https://arxiv.org/pdf/2004.02383#page=121) occur on PDF pages 56 and 121 of the lecture notes. Use the arXiv pagination for these links.
- In Henriques and Tener's [annulus semigroup paper](https://arxiv.org/pdf/2410.05929), Lemma 4.18 and Propositions 5.4 and 5.11 occur on pages 25, 30 and 32. In their [paper on the associated unitary vertex operator algebra](https://arxiv.org/pdf/2507.20735), the single link on manuscript p. 12 opens at Lemma 4.18 on p. 21. For the other two results in that group, see Lemma 4.15 on p. 18 and Lemma 4.19 on p. 22.
- [Kawahigashi and Longo](https://arxiv.org/pdf/math-ph/0304022) give Proposition 2.1 on p. 6 and Theorem 5.5 with Table 1 on p. 34. [Fewster and Hollands, Theorem 4.1](https://arxiv.org/pdf/math-ph/0412028#page=16) is a line inequality. The circle estimate in manuscript §4.3 needs its own argument.

For numbering checks including Xu's hypotheses, the normalization in Chen's equation (10) and the assumptions behind the annulus calculation, see the [dependency notes](limitations.md#source-checks-for-the-argument). The audit did not establish independent peer review, verify every cited equation against a final journal version or confirm the precise wording of Goodman and Wallach's Proposition 2.1 from the [1985 article](https://www.sciencedirect.com/science/article/pii/0022123685900904). Link status can change as servers and unversioned preprints change.

## Recounting the links

This read-only check uses `pypdf` (tested with 6.21.4) from the repository root. It prints `44 40 36` without contacting the publishers.

```python
from pypdf import PdfReader

paper = PdfReader("research/rt-transition/paper/rt-transition.pdf")
links = []
for page in paper.pages:
    for annotation in page.get("/Annots", []):
        uri = annotation.get_object().get("/A", {}).get("/URI")
        if uri:
            links.append(uri)
print(len(links), len(set(links)), len({url.split("#")[0] for url in links}))
```
