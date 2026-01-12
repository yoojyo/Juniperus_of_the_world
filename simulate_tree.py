#! /usr/bin/env python
# -*- coding: utf-8 -*-

import dendropy
from dendropy.simulate import treesim


sp_tree_str = """\
(Outgroup:0.0113809,(J_squamata:0.00402399,(((J_recurva:0.00454927,J_caespitosa:0.00338945)100:0.000859865,(J_pingii:0.00387749,(J_coxii:0.00476404,(J_indica:0.00662009,wilsonii:0.0071783)71:0.000776988)100:0.000828938)100:0.000524165)100:0.000375973,((J_przewalskii:0.00334828,J_komarovii:0.00331674)100:0.00097622,((J_complex2:0.0045334,J_complex4:0.00382232)100:0.000527756,(J_complex3:0.00565862,J_complex1:0.00608925)100:0.00118809)59:0.000305439)100:0.000426804)95:0.000274791)1:0.0113809);
"""

sp_tree = dendropy.Tree.get(data=sp_tree_str, schema="newick")
gene_to_species_map = dendropy.TaxonNamespaceMapping.create_contained_taxon_mapping(
        containing_taxon_namespace=sp_tree.taxon_namespace,
        num_contained=1)

with open("simulated.scaled_4.trees", "w") as f:
    for i in range(20000):
        gene_tree = treesim.contained_coalescent_tree(containing_tree=sp_tree, gene_to_containing_taxon_map=gene_to_species_map)
        f.write(gene_tree.as_string(schema='newick'))


#print(gene_tree.as_ascii_plot())
