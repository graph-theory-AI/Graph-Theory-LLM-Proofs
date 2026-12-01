# Results

Auto-generated from `attacks_landmark/*/verdict.json` by `python attack.py summary`.
**These are unrefereed model self-reports.** A `proved` / `disproved` label is
not a theorem. `would_publish` is the model's own claim that it would submit
the writeup to a journal. When a writeup says that another author's work
contains an error or a gap, that is the model's statement: we have not checked
it and do not endorse it.

Catalog: [mlelarge/graph-conjectures](https://graph-theory-ai.github.io/graph-conjectures).
Model: `gpt-6.2-astra`, reasoning effort `max`, `mode=pro`. Ultra / 64-subagent
runs were not used.

## Counts

Finished attacks with a verdict: **133**.
Spend (promo ledger × prepaid FX): **€387.30** billed USD
**$373.92** / budget €400
(safety margin €12).

| verdict | n | would_publish |
| --- | ---: | ---: |
| proved | 3 | 3 |
| already_resolved | 18 | 0 |
| partial | 112 | 82 |

## Claimed proofs (3)

| id | conf. | publish? | one line |
| --- | --- | --- | --- |
| [`approximation_ratio_for_maximum_edge_disjoint_paths_problem`](http://www.openproblemgarden.org/op/approximation_ratio_for_maximum_edge_disjoint_paths_problem) · [artifact](attacks_landmark/approximation_ratio_for_maximum_edge_disjoint_paths_problem/) | high | yes | For some absolute c > 0, undirected planar MaxEDP admits a polynomial-time O(sqrt(n)/(log log n)^c)-approximation with congestion one. |
| [`chromatic_number_of_frac_3_3_power_of_graph`](http://www.openproblemgarden.org/op/chromatic_number_of_frac_3_3_power_of_graph) · [artifact](attacks_landmark/chromatic_number_of_frac_3_3_power_of_graph/) | high | yes | One color for a spanning star forest of incidences and two disjoint palettes of Δ colors suffice to color every G^{3/3} with Δ ≥ 2. |
| [`linial_berge_path_partition_duality`](http://www.openproblemgarden.org/op/linial_berge_path_partition_duality) · [artifact](attacks_landmark/linial_berge_path_partition_duality/) | high | yes | A depth-first search forest converts the stable-cut certificate of an acyclic spanning subdigraph into k disjoint stable sets of the original digraph, proving the stated inequality. |

## Claimed counterexamples (0)

| id | conf. | publish? | one line |
| --- | --- | --- | --- |

## Already resolved (model says the literature already closed it) (18)

| id | conf. | publish? | one line |
| --- | --- | --- | --- |
| [`3_decomposition_conjecture`](http://www.openproblemgarden.org/op/3_decomposition_conjecture) · [artifact](attacks_landmark/3_decomposition_conjecture/) | high | no | Jicheng Ma proved the 3-Decomposition Conjecture for every finite connected cubic loopless multigraph. |
| [`antidirected_trees_in_digraphs`](http://www.openproblemgarden.org/op/antidirected_trees_in_digraphs) · [artifact](attacks_landmark/antidirected_trees_in_digraphs/) | high | no | Santos, Stein and Williams proved the full arc-density conjecture in Theorem 6.1 of arXiv:2609.09142v2. |
| [`approximation_ratio_for_k_outerplanar_graphs`](http://www.openproblemgarden.org/op/approximation_ratio_for_k_outerplanar_graphs) · [artifact](attacks_landmark/approximation_ratio_for_k_outerplanar_graphs/) | high | no | Both problems admit a constant-factor approximation for each fixed width, but a single polynomial-time constant-factor approximation independent of width would put NP in deterministic quasipolynomial time. |
| [`bene_conjecture_graph_theoretic_form_0`](http://www.openproblemgarden.org/op/bene_conjecture_graph_theoretic_form_0) · [artifact](attacks_landmark/bene_conjecture_graph_theoretic_form_0/) | high | no | Chojecki disproved the graph-theoretic Beneš conjecture: even with F(L) fixed at 2, R(L) has no finite upper bound over simple regular ordered two-stage graphs. |
| [`bm-033`](https://graph-theory-ai.github.io/graph-conjectures/arxiv/bm-033/) · [artifact](attacks_landmark/bm-033/) | high | no | GPT-6 Astra found a counting proof of the full Erdős–Sós conjecture with the exact strict edge threshold. |
| [`bm-039`](https://graph-theory-ai.github.io/graph-conjectures/arxiv/bm-039/) · [artifact](attacks_landmark/bm-039/) | high | no | For every tree on n ≥ 2 vertices, r(T,T) ≤ 2n−2 is the two-colour case of Theorem 2 in David R. Wood’s The Erdős–Sós Theorem. |
| [`bm-046`](https://graph-theory-ai.github.io/graph-conjectures/arxiv/bm-046/) · [artifact](attacks_landmark/bm-046/) | high | no | Liu and Meng disproved the conjecture for r = 3 and k = 7. |
| [`bm-091`](https://graph-theory-ai.github.io/graph-conjectures/arxiv/bm-091/) · [artifact](attacks_landmark/bm-091/) | high | no | Jorik Jooken disproved the conjecture by constructing bipartite hypotraceable graphs of every even order n ≥ 200. |
| [`crossing_numbers_and_coloring`](http://www.openproblemgarden.org/op/crossing_numbers_and_coloring) · [artifact](attacks_landmark/crossing_numbers_and_coloring/) | medium | no | Ankan Sadhu gives a proof of Albertson’s conjecture for every positive integer t in Theorem 1.1 of arXiv:2609.01682v3. |
| [`large_induced_forest_in_a_planar_graph`](http://www.openproblemgarden.org/op/large_induced_forest_in_a_planar_graph) · [artifact](attacks_landmark/large_induced_forest_in_a_planar_graph/) | high | no | The Albertson–Berman conjecture is false: a simple planar triangulation on 31 vertices has no induced forest on more than 15 vertices. |
| [`monochromatic_vertex_colorings_inherited_from_perfect_matchings`](http://www.openproblemgarden.org/op/monochromatic_vertex_colorings_inherited_from_perfect_matchings) · [artifact](attacks_landmark/monochromatic_vertex_colorings_inherited_from_perfect_matchings/) | high | no | Rishi Rajasekaran’s Lean-verified proof rules out every even n ≥ 6 with d ≥ 3, allowing arbitrary complex weights, parallel edges, and different colors at the two endpoints of an edge. |
| [`nearly_spanning_regular_subgraphs`](http://www.openproblemgarden.org/op/nearly_spanning_regular_subgraphs) · [artifact](attacks_landmark/nearly_spanning_regular_subgraphs/) | high | no | Varun Sivashankar proved the Alon–Mubayi conjecture for every fixed k, with uncovered fraction at most O(k/√r). |
| [`partial_list_coloring`](http://www.openproblemgarden.org/op/partial_list_coloring) · [artifact](attacks_landmark/partial_list_coloring/) | high | no | Jonathan A. Noel disproved the conjecture with a 14-vertex graph for which the conjecture requires 10 colorable vertices but a specific list assignment permits at most 9. |
| [`partial_list_coloring_0`](http://www.openproblemgarden.org/op/partial_list_coloring_0) · [artifact](attacks_landmark/partial_list_coloring_0/) | high | no | Jonathan A. Noel’s 14-vertex counterexample disproves Iradmusa’s ratio inequality for r = 2 and s = 3. |
| [`petersen_coloring_conjecture`](http://www.openproblemgarden.org/op/petersen_coloring_conjecture) · [artifact](attacks_landmark/petersen_coloring_conjecture/) | high | no | Jaeger's conjecture is false: two explicit bridgeless cubic graphs on 52 vertices admit no Petersen coloring. |
| [`seymours_self_minor_conjecture`](http://www.openproblemgarden.org/op/seymours_self_minor_conjecture) · [artifact](attacks_landmark/seymours_self_minor_conjecture/) | high | no | Oporowski disproved the conjecture as stated in 1990, and Krill later gave a counterexample at every uncountable cardinality. |
| [`shuffle_exchange_conjecture_graph_theoretic_form`](http://www.openproblemgarden.org/op/shuffle_exchange_conjecture_graph_theoretic_form) · [artifact](attacks_landmark/shuffle_exchange_conjecture_graph_theoretic_form/) | high | no | Chojecki disproved the conjecture by showing that r(k,3)=6 for every k≥3, rather than the predicted five stages. |
| [`the_crossing_number_of_the_hypercube`](http://www.openproblemgarden.org/op/the_crossing_number_of_the_hypercube) · [artifact](attacks_landmark/the_crossing_number_of_the_hypercube/) | high | no | Yang, Wang, Wang, and Zhou proved that the limsup of cr(Q_d)/4^d is at most 26695/172032, strictly below 5/32. |

## Ill-posed / no determinate statement as supplied (0)

| id | conf. | publish? | one line |
| --- | --- | --- | --- |

## Coverage

The sweep queue is the easiest-first open/partial arXiv ranking (311
records, including a handful of questions restored after catalog extraction
fixes). Open Problem Garden entries were **not** attacked.

Queue records not yet attacked: **178** (plus 0 skipped without a model call).

| id | tier | score | paper |
| --- | ---: | ---: | --- |
| [`unit_vector_flows`](http://www.openproblemgarden.org/op/unit_vector_flows) | 1 | 4 | Medium |
| [`4_connected_graphs_are_not_uniquely_hamiltonian`](http://www.openproblemgarden.org/op/4_connected_graphs_are_not_uniquely_hamiltonian) | 1 |  | Medium |
| [`5_local_tensions`](http://www.openproblemgarden.org/op/5_local_tensions) | 1 |  | Medium |
| [`a_homomorphism_problem_for_flows`](http://www.openproblemgarden.org/op/a_homomorphism_problem_for_flows) | 1 | 3 | Medium |
| [`almost_all_non_hamiltonian_3_regular_graphs_are_1_connected`](http://www.openproblemgarden.org/op/almost_all_non_hamiltonian_3_regular_graphs_are_1_connected) | 1 |  | Medium |
| [`arc_disjoint_directed_cycles_in_regular_directed_graphs`](http://www.openproblemgarden.org/op/arc_disjoint_directed_cycles_in_regular_directed_graphs) | 1 |  | Medium |
| [`arc_disjoint_strongly_connected_spanning_subdigraphs`](http://www.openproblemgarden.org/op/arc_disjoint_strongly_connected_spanning_subdigraphs) | 1 | 3 | Medium |
| [`asymptotic_distribution_of_form_of_polyhedra`](http://www.openproblemgarden.org/op/asymptotic_distribution_of_form_of_polyhedra) | 1 |  | Medium |
| [`bounding_the_chromatic_number_of_triangle_free_graphs_with_fixed_maximum_degree`](http://www.openproblemgarden.org/op/bounding_the_chromatic_number_of_triangle_free_graphs_with_fixed_maximum_degree) | 1 |  | Medium |
| [`choosability_of_graph_powers`](http://www.openproblemgarden.org/op/choosability_of_graph_powers) | 1 |  | Medium |
| [`circular_chromatic_number_of_triangle_free_planar_graphs`](http://www.openproblemgarden.org/op/circular_chromatic_number_of_triangle_free_planar_graphs) | 1 |  | Medium |
| [`coloring_the_union_of_degenerate_graphs`](http://www.openproblemgarden.org/op/coloring_the_union_of_degenerate_graphs) | 1 |  | Medium |
| [`complete_bipartite_subgraphs_of_perfect_graphs`](http://www.openproblemgarden.org/op/complete_bipartite_subgraphs_of_perfect_graphs) | 1 |  | Medium |
| [`cores_of_cayley_graphs`](http://www.openproblemgarden.org/op/cores_of_cayley_graphs) | 1 | 3 | Medium |
| [`counting_3_colorings_of_the_hex_lattice`](http://www.openproblemgarden.org/op/counting_3_colorings_of_the_hex_lattice) | 1 |  | Medium |
| [`crossing_sequences`](http://www.openproblemgarden.org/op/crossing_sequences) | 1 | 3 | Medium |
| [`cyclic_spanning_subdigraph_with_small_cyclomatic_number`](http://www.openproblemgarden.org/op/cyclic_spanning_subdigraph_with_small_cyclomatic_number) | 1 |  | Medium |
| [`decomposing_an_eulerian_graph_into_cycles_with_no_two_consecutives_edges_on_a_prescirbed_eulerian_tour`](http://www.openproblemgarden.org/op/decomposing_an_eulerian_graph_into_cycles_with_no_two_consecutives_edges_on_a_prescirbed_eulerian_tour) | 1 |  | Medium |
| [`decomposing_the_prism_of_a_3_connected_cubic_planar_graphs_in_hamilton_cycles`](http://www.openproblemgarden.org/op/decomposing_the_prism_of_a_3_connected_cubic_planar_graphs_in_hamilton_cycles) | 1 | 3 | Medium |
| [`do_any_three_longest_paths_in_a_connected_graph_have_a_vertex_in_common`](http://www.openproblemgarden.org/op/do_any_three_longest_paths_in_a_connected_graph_have_a_vertex_in_common) | 1 | 3 | Medium |
| [`domination_in_cubic_graphs`](http://www.openproblemgarden.org/op/domination_in_cubic_graphs) | 1 |  | Medium |
| [`drawing_disconnected_graphs_on_surfaces`](http://www.openproblemgarden.org/op/drawing_disconnected_graphs_on_surfaces) | 1 | 3 | Medium |
| [`earth_moon_problem`](http://www.openproblemgarden.org/op/earth_moon_problem) | 1 | 3 | Medium |
| [`every_4_connected_toroidal_graph_has_a_hamilton_cycle`](http://www.openproblemgarden.org/op/every_4_connected_toroidal_graph_has_a_hamilton_cycle) | 1 |  | Medium |
| [`exact_colorings_of_graphs`](http://www.openproblemgarden.org/op/exact_colorings_of_graphs) | 1 | 3 | Medium |
| [`forcing_a_k_6_minor`](http://www.openproblemgarden.org/op/forcing_a_k_6_minor) | 1 | 3 | Medium |
| [`fractional_hadwiger`](http://www.openproblemgarden.org/op/fractional_hadwiger) | 1 |  | Medium |
| [`friendly_partitions`](http://www.openproblemgarden.org/op/friendly_partitions) | 1 | 3 | Medium |
| [`grahams_conjecture_on_tree_reconstruction`](http://www.openproblemgarden.org/op/grahams_conjecture_on_tree_reconstruction) | 1 | 3 | Medium |
| [`half_integral_flow_polynomial_values`](http://www.openproblemgarden.org/op/half_integral_flow_polynomial_values) | 1 |  | Medium |
| [`hamiltonian_cycles_in_line_graphs_of_infinite_graphs`](http://www.openproblemgarden.org/op/hamiltonian_cycles_in_line_graphs_of_infinite_graphs) | 1 | 3 | Medium |
| [`hamiltonian_cycles_in_powers_of_infinite_graphs`](http://www.openproblemgarden.org/op/hamiltonian_cycles_in_powers_of_infinite_graphs) | 1 |  | Medium |
| [`high_girth_low_degree_4_chromatic_graphs`](http://www.openproblemgarden.org/op/high_girth_low_degree_4_chromatic_graphs) | 1 |  | Medium |
| [`large_acyclic_induced_subdigraph_in_a_planar_oriented_graph`](http://www.openproblemgarden.org/op/large_acyclic_induced_subdigraph_in_a_planar_oriented_graph) | 1 | 3 | Medium |
| [`linear_hypergraphs_with_dimension_3`](http://www.openproblemgarden.org/op/linear_hypergraphs_with_dimension_3) | 1 |  | Medium |
| [`list_chromatic_number_and_maximum_degree_of_bipartite_graphs`](http://www.openproblemgarden.org/op/list_chromatic_number_and_maximum_degree_of_bipartite_graphs) | 1 | 3 | Medium |
| [`list_colorings_of_edge_critical_graphs`](http://www.openproblemgarden.org/op/list_colorings_of_edge_critical_graphs) | 1 |  | Medium |
| [`list_total_colouring_conjecture`](http://www.openproblemgarden.org/op/list_total_colouring_conjecture) | 1 |  | Medium |
| [`lovasz_path_removal_conjecture`](http://www.openproblemgarden.org/op/lovasz_path_removal_conjecture) | 1 |  | Medium |
| [`minimum_number_of_transitive_subtournaments_of_order_3_in_a_tournament`](http://www.openproblemgarden.org/op/minimum_number_of_transitive_subtournaments_of_order_3_in_a_tournament) | 1 |  | Medium |
| [`negative_association_in_uniform_forests`](http://www.openproblemgarden.org/op/negative_association_in_uniform_forests) | 1 | 3 | Medium |
| [`odd_cycle_transversal_in_triangle_free_graphs`](http://www.openproblemgarden.org/op/odd_cycle_transversal_in_triangle_free_graphs) | 1 | 3 | Medium |
| [`odd_cycles_and_low_oddness`](http://www.openproblemgarden.org/op/odd_cycles_and_low_oddness) | 1 |  | Medium |
| [`oriented_chromatic_number_of_planar_graphs`](http://www.openproblemgarden.org/op/oriented_chromatic_number_of_planar_graphs) | 1 | 3 | Medium |
| [`packing_t_joins`](http://www.openproblemgarden.org/op/packing_t_joins) | 1 | 3 | Medium |
| [`partition_of_a_cubic_3_connected_graphs_into_paths_of_length_2`](http://www.openproblemgarden.org/op/partition_of_a_cubic_3_connected_graphs_into_paths_of_length_2) | 1 |  | Medium |
| [`partitioning_edge_connectivity`](http://www.openproblemgarden.org/op/partitioning_edge_connectivity) | 1 |  | Medium |
| [`simultaneous_partition_of_hypergraphs`](http://www.openproblemgarden.org/op/simultaneous_partition_of_hypergraphs) | 1 |  | Medium |
| [`stable_set_meeting_all_longest_directed_paths`](http://www.openproblemgarden.org/op/stable_set_meeting_all_longest_directed_paths) | 1 |  | Medium |
| [`star_chromatic_index_of_complete_graphs`](http://www.openproblemgarden.org/op/star_chromatic_index_of_complete_graphs) | 1 |  | Medium |
| [`strong_edge_colouring_conjecture`](http://www.openproblemgarden.org/op/strong_edge_colouring_conjecture) | 1 | 3 | Medium |
| [`switching_reconstruction_conjecture`](http://www.openproblemgarden.org/op/switching_reconstruction_conjecture) | 1 |  | Medium |
| [`the_bermond_thomassen_conjecture`](http://www.openproblemgarden.org/op/the_bermond_thomassen_conjecture) | 1 | 3 | Medium |
| [`three_4_flows_conjecture`](http://www.openproblemgarden.org/op/three_4_flows_conjecture) | 1 |  | Medium |
| [`turan_number_of_a_finite_family`](http://www.openproblemgarden.org/op/turan_number_of_a_finite_family) | 1 | 3 | Medium |
| [`turans_problem_for_hypergraphs`](http://www.openproblemgarden.org/op/turans_problem_for_hypergraphs) | 1 |  | Medium |
| [`weak_pentagon_problem`](http://www.openproblemgarden.org/op/weak_pentagon_problem) | 1 | 3 | Medium |
| [`weighted_colouring_of_hexagonal_graphs`](http://www.openproblemgarden.org/op/weighted_colouring_of_hexagonal_graphs) | 1 | 3 | Medium |
| [`3_colourability_of_arrangements_of_great_circles`](http://www.openproblemgarden.org/op/3_colourability_of_arrangements_of_great_circles) | 1 | 2 | Medium |
| [`cycles_in_graphs_of_large_chromatic_number`](http://www.openproblemgarden.org/op/cycles_in_graphs_of_large_chromatic_number) | 1 | 2 | Medium |
| [`decomposing_k_arc_strong_tournament_into_k_spanning_strong_digraphs`](http://www.openproblemgarden.org/op/decomposing_k_arc_strong_tournament_into_k_spanning_strong_digraphs) | 1 | 2 | Medium |
| [`good_edge_labelings`](http://www.openproblemgarden.org/op/good_edge_labelings) | 1 | 2 | Medium |
| [`hamilton_cycle_in_small_d_diregular_graphs`](http://www.openproblemgarden.org/op/hamilton_cycle_in_small_d_diregular_graphs) | 1 | 2 | Medium |
| [`intersecting_two_perfect_matchings`](http://www.openproblemgarden.org/op/intersecting_two_perfect_matchings) | 1 | 2 | Medium |
| [`kriesells_conjecture`](http://www.openproblemgarden.org/op/kriesells_conjecture) | 1 | 2 | Medium |
| [`matching_cut_and_girth`](http://www.openproblemgarden.org/op/matching_cut_and_girth) | 1 | 2 | Medium |
| [`minimal_graphs_with_a_prescribed_number_of_spanning_trees`](http://www.openproblemgarden.org/op/minimal_graphs_with_a_prescribed_number_of_spanning_trees) | 1 | 2 | Medium |
| [`signing_a_graph_to_have_small_magnitude_eigenvalues`](http://www.openproblemgarden.org/op/signing_a_graph_to_have_small_magnitude_eigenvalues) | 1 | 2 | Medium |
| [`subgraph_of_large_average_degree_and_large_average_degree`](http://www.openproblemgarden.org/op/subgraph_of_large_average_degree_and_large_average_degree) | 1 | 2 | Medium |
| [`switching_reconstruction_of_digraphs`](http://www.openproblemgarden.org/op/switching_reconstruction_of_digraphs) | 1 | 2 | Medium |
| [`universal_steiner_triple_systems`](http://www.openproblemgarden.org/op/universal_steiner_triple_systems) | 1 | 2 | Medium |
| [`obstacle_number_of_planar_graphs`](http://www.openproblemgarden.org/op/obstacle_number_of_planar_graphs) | 2 | 4 | Low |
| [`circular_choosability_of_planar_graphs`](http://www.openproblemgarden.org/op/circular_choosability_of_planar_graphs) | 2 |  | Low |
| [`weak_saturation_of_the_cube_in_the_clique`](http://www.openproblemgarden.org/op/weak_saturation_of_the_cube_in_the_clique) | 2 |  | Low |
| [`3_decomposition_conjecture__b`](http://www.openproblemgarden.org/op/3_decomposition_conjecture) | 0 | 5 | High |
| [`erdos_faber_lovasz_conjecture__b`](http://www.openproblemgarden.org/op/erdos_faber_lovasz_conjecture) | 0 | 5 | High |
| [`3_edge_coloring_conjecture__b`](http://www.openproblemgarden.org/op/3_edge_coloring_conjecture) | 0 | 4 | High |
| [`are_almost_all_graphs_determined_by_their_spectrum__b`](http://www.openproblemgarden.org/op/are_almost_all_graphs_determined_by_their_spectrum) | 0 | 4 | High |
| [`are_different_notions_of_the_crossing_number_the_same__b`](http://www.openproblemgarden.org/op/are_different_notions_of_the_crossing_number_the_same) | 0 | 4 | High |
| [`bouchets_6_flow_conjecture__b`](http://www.openproblemgarden.org/op/bouchets_6_flow_conjecture) | 0 | 4 | High |
| [`chords_of_longest_cycles__b`](http://www.openproblemgarden.org/op/chords_of_longest_cycles) | 0 | 4 | High |
| [`crossing_numbers_and_coloring__b`](http://www.openproblemgarden.org/op/crossing_numbers_and_coloring) | 0 | 4 | High |
| [`decomposing_a_connected_graph_into_paths__b`](http://www.openproblemgarden.org/op/decomposing_a_connected_graph_into_paths) | 0 | 4 | High |
| [`decomposing_an_even_tournament_in_directed_paths__b`](http://www.openproblemgarden.org/op/decomposing_an_even_tournament_in_directed_paths) | 0 | 4 | High |
| [`directed_cycle_of_length_twice_the_minimum_outdegree__b`](http://www.openproblemgarden.org/op/directed_cycle_of_length_twice_the_minimum_outdegree) | 0 | 4 | High |
| [`hamiltonian_cycles_in_line_graphs__b`](http://www.openproblemgarden.org/op/hamiltonian_cycles_in_line_graphs) | 0 | 4 | High |
| [`hamiltonian_paths_and_cycles_in_vertex_transitive_graphs__b`](http://www.openproblemgarden.org/op/hamiltonian_paths_and_cycles_in_vertex_transitive_graphs) | 0 | 4 | High |
| [`jorgensens_conjecture__b`](http://www.openproblemgarden.org/op/jorgensens_conjecture) | 0 | 4 | High |
| [`linial_berge_path_partition_duality__b`](http://www.openproblemgarden.org/op/linial_berge_path_partition_duality) | 0 | 4 | High |
| [`mapping_planar_graphs_to_odd_cycles__b`](http://www.openproblemgarden.org/op/mapping_planar_graphs_to_odd_cycles) | 0 | 4 | High |
| [`petersen_coloring_conjecture__b`](http://www.openproblemgarden.org/op/petersen_coloring_conjecture) | 0 | 4 | High |
| [`reeds_omega_delta_and_chi_conjecture__b`](http://www.openproblemgarden.org/op/reeds_omega_delta_and_chi_conjecture) | 0 | 4 | High |
| [`small_universal_point_sets_for_planar_graphs__b`](http://www.openproblemgarden.org/op/small_universal_point_sets_for_planar_graphs) | 0 | 4 | High |
| [`splitting_a_digraph_with_minimum_outdegree_constraints__b`](http://www.openproblemgarden.org/op/splitting_a_digraph_with_minimum_outdegree_constraints) | 0 | 4 | High |
| [`unfriendly_partitions__b`](http://www.openproblemgarden.org/op/unfriendly_partitions) | 0 | 4 | High |
| [`uniquely_hamiltonian_graphs__b`](http://www.openproblemgarden.org/op/uniquely_hamiltonian_graphs) | 0 | 4 | High |
| [`woodalls_conjecture__b`](http://www.openproblemgarden.org/op/woodalls_conjecture) | 0 | 4 | High |
| [`bm-013__b`](https://graph-theory-ai.github.io/graph-conjectures/arxiv/bm-013__b/) | 0 |  | Bondy–Murty Appendix A |
| [`bm-014__b`](https://graph-theory-ai.github.io/graph-conjectures/arxiv/bm-014__b/) | 0 |  | Bondy–Murty Appendix A |
| [`bm-016__b`](https://graph-theory-ai.github.io/graph-conjectures/arxiv/bm-016__b/) | 0 |  | Bondy–Murty Appendix A |
| [`bm-021__b`](https://graph-theory-ai.github.io/graph-conjectures/arxiv/bm-021__b/) | 0 |  | Bondy–Murty Appendix A |
| [`bm-022__b`](https://graph-theory-ai.github.io/graph-conjectures/arxiv/bm-022__b/) | 0 |  | Bondy–Murty Appendix A |
| [`bm-025__b`](https://graph-theory-ai.github.io/graph-conjectures/arxiv/bm-025__b/) | 0 |  | Bondy–Murty Appendix A |
| [`bm-026__b`](https://graph-theory-ai.github.io/graph-conjectures/arxiv/bm-026__b/) | 0 |  | Bondy–Murty Appendix A |
| [`bm-031__b`](https://graph-theory-ai.github.io/graph-conjectures/arxiv/bm-031__b/) | 0 |  | Bondy–Murty Appendix A |
| [`bm-032__b`](https://graph-theory-ai.github.io/graph-conjectures/arxiv/bm-032__b/) | 0 |  | Bondy–Murty Appendix A |
| [`bm-033__b`](https://graph-theory-ai.github.io/graph-conjectures/arxiv/bm-033__b/) | 0 |  | Bondy–Murty Appendix A |
| [`bm-034__b`](https://graph-theory-ai.github.io/graph-conjectures/arxiv/bm-034__b/) | 0 |  | Bondy–Murty Appendix A |
| [`bm-037__b`](https://graph-theory-ai.github.io/graph-conjectures/arxiv/bm-037__b/) | 0 |  | Bondy–Murty Appendix A |
| [`bm-038__b`](https://graph-theory-ai.github.io/graph-conjectures/arxiv/bm-038__b/) | 0 |  | Bondy–Murty Appendix A |
| [`bm-039__b`](https://graph-theory-ai.github.io/graph-conjectures/arxiv/bm-039__b/) | 0 |  | Bondy–Murty Appendix A |
| [`bm-042__b`](https://graph-theory-ai.github.io/graph-conjectures/arxiv/bm-042__b/) | 0 |  | Bondy–Murty Appendix A |
| [`bm-045__b`](https://graph-theory-ai.github.io/graph-conjectures/arxiv/bm-045__b/) | 0 |  | Bondy–Murty Appendix A |
| [`bm-046__b`](https://graph-theory-ai.github.io/graph-conjectures/arxiv/bm-046__b/) | 0 |  | Bondy–Murty Appendix A |
| [`bm-050__b`](https://graph-theory-ai.github.io/graph-conjectures/arxiv/bm-050__b/) | 0 |  | Bondy–Murty Appendix A |
| [`bm-053__b`](https://graph-theory-ai.github.io/graph-conjectures/arxiv/bm-053__b/) | 0 |  | Bondy–Murty Appendix A |
| [`bm-054__b`](https://graph-theory-ai.github.io/graph-conjectures/arxiv/bm-054__b/) | 0 |  | Bondy–Murty Appendix A |
| [`bm-057__b`](https://graph-theory-ai.github.io/graph-conjectures/arxiv/bm-057__b/) | 0 |  | Bondy–Murty Appendix A |
| [`bm-062__b`](https://graph-theory-ai.github.io/graph-conjectures/arxiv/bm-062__b/) | 0 |  | Bondy–Murty Appendix A |
| [`bm-064__b`](https://graph-theory-ai.github.io/graph-conjectures/arxiv/bm-064__b/) | 0 |  | Bondy–Murty Appendix A |
| [`bm-065__b`](https://graph-theory-ai.github.io/graph-conjectures/arxiv/bm-065__b/) | 0 |  | Bondy–Murty Appendix A |
| [`bm-066__b`](https://graph-theory-ai.github.io/graph-conjectures/arxiv/bm-066__b/) | 0 |  | Bondy–Murty Appendix A |
| [`bm-070__b`](https://graph-theory-ai.github.io/graph-conjectures/arxiv/bm-070__b/) | 0 |  | Bondy–Murty Appendix A |
| [`bm-079__b`](https://graph-theory-ai.github.io/graph-conjectures/arxiv/bm-079__b/) | 0 |  | Bondy–Murty Appendix A |
| [`bm-080__b`](https://graph-theory-ai.github.io/graph-conjectures/arxiv/bm-080__b/) | 0 |  | Bondy–Murty Appendix A |
| [`bm-085__b`](https://graph-theory-ai.github.io/graph-conjectures/arxiv/bm-085__b/) | 0 |  | Bondy–Murty Appendix A |
| [`bm-088__b`](https://graph-theory-ai.github.io/graph-conjectures/arxiv/bm-088__b/) | 0 |  | Bondy–Murty Appendix A |
| [`bm-089__b`](https://graph-theory-ai.github.io/graph-conjectures/arxiv/bm-089__b/) | 0 |  | Bondy–Murty Appendix A |
| [`bm-090__b`](https://graph-theory-ai.github.io/graph-conjectures/arxiv/bm-090__b/) | 0 |  | Bondy–Murty Appendix A |
| [`bm-091__b`](https://graph-theory-ai.github.io/graph-conjectures/arxiv/bm-091__b/) | 0 |  | Bondy–Murty Appendix A |
| [`3_flow_conjecture__b`](http://www.openproblemgarden.org/op/3_flow_conjecture) | 0 | 3 | High |
| [`57_regular_moore_graph__b`](http://www.openproblemgarden.org/op/57_regular_moore_graph) | 0 |  | High |
| [`acyclic_list_colouring_of_planar_graphs__b`](http://www.openproblemgarden.org/op/acyclic_list_colouring_of_planar_graphs) | 0 | 3 | High |
| [`behzads_conjecture__b`](http://www.openproblemgarden.org/op/behzads_conjecture) | 0 | 3 | High |
| [`bene_conjecture_graph_theoretic_form_0__b`](http://www.openproblemgarden.org/op/bene_conjecture_graph_theoretic_form_0) | 0 |  | High |
| [`caccetta_haggkvist_conjecture__b`](http://www.openproblemgarden.org/op/caccetta_haggkvist_conjecture) | 0 |  | Outstanding |
| [`coloring_and_immersion__b`](http://www.openproblemgarden.org/op/coloring_and_immersion) | 0 | 3 | High |
| [`consecutive_non_orientable_embedding_obstructions__b`](http://www.openproblemgarden.org/op/consecutive_non_orientable_embedding_obstructions) | 0 |  | High |
| [`edge_list_coloring_conjecture__b`](http://www.openproblemgarden.org/op/edge_list_coloring_conjecture) | 0 |  | High |
| [`edge_reconstruction_conjecture__b`](http://www.openproblemgarden.org/op/edge_reconstruction_conjecture) | 0 |  | High |
| [`faithful_cycle_covers__b`](http://www.openproblemgarden.org/op/faithful_cycle_covers) | 0 |  | High |
| [`graceful_tree_conjecture__b`](http://www.openproblemgarden.org/op/graceful_tree_conjecture) | 0 | 3 | High |
| [`hamiltonicity_of_cayley_graphs__b`](http://www.openproblemgarden.org/op/hamiltonicity_of_cayley_graphs) | 0 | 3 | High |
| [`high_connectivity_no_k_n__b`](http://www.openproblemgarden.org/op/high_connectivity_no_k_n) | 0 | 3 | High |
| [`hoand_reed_conjecture__b`](http://www.openproblemgarden.org/op/hoand_reed_conjecture) | 0 |  | High |
| [`long_directed_cycles_in_digraph_with_minimum_in_and_out_degree__b`](http://www.openproblemgarden.org/op/long_directed_cycles_in_digraph_with_minimum_in_and_out_degree) | 0 |  | High |
| [`monochromatic_reachability_vs_rainbow_triangles__b`](http://www.openproblemgarden.org/op/monochromatic_reachability_vs_rainbow_triangles) | 0 | 3 | High |
| [`monochromatic_vertex_colorings_inherited_from_perfect_matchings__b`](http://www.openproblemgarden.org/op/monochromatic_vertex_colorings_inherited_from_perfect_matchings) | 0 | 3 | High |
| [`monochromatoc_reachability_in_arc_colored_digraphs__b`](http://www.openproblemgarden.org/op/monochromatoc_reachability_in_arc_colored_digraphs) | 0 |  | High |
| [`multicolour_erdos_hajnal_conjecture__b`](http://www.openproblemgarden.org/op/multicolour_erdos_hajnal_conjecture) | 0 | 3 | High |
| [`nearly_spanning_regular_subgraphs__b`](http://www.openproblemgarden.org/op/nearly_spanning_regular_subgraphs) | 0 |  | High |
| [`oriented_trees_in_n_chromatic_digraphs__b`](http://www.openproblemgarden.org/op/oriented_trees_in_n_chromatic_digraphs) | 0 | 3 | High |
| [`partial_list_coloring__b`](http://www.openproblemgarden.org/op/partial_list_coloring) | 0 | 3 | High |
| [`partial_list_coloring_0__b`](http://www.openproblemgarden.org/op/partial_list_coloring_0) | 0 | 3 | High |
| [`pebbling_a_cartesian_product__b`](http://www.openproblemgarden.org/op/pebbling_a_cartesian_product) | 0 | 3 | High |
| [`pentagon_problem__b`](http://www.openproblemgarden.org/op/pentagon_problem) | 0 |  | High |
| [`seymours_self_minor_conjecture__b`](http://www.openproblemgarden.org/op/seymours_self_minor_conjecture) | 0 | 3 | High |
| [`shannon_capacity_of_the_seven_cycle__b`](http://www.openproblemgarden.org/op/shannon_capacity_of_the_seven_cycle) | 0 | 3 | High |
| [`shuffle_exchange_conjecture_graph_theoretic_form__b`](http://www.openproblemgarden.org/op/shuffle_exchange_conjecture_graph_theoretic_form) | 0 |  | High |
| [`strong_colorability__b`](http://www.openproblemgarden.org/op/strong_colorability) | 0 | 3 | High |
| [`the_erdos_hajnal_conjecture__b`](http://www.openproblemgarden.org/op/the_erdos_hajnal_conjecture) | 0 | 3 | High |
| [`triangle_free_strongly_regular_graphs__b`](http://www.openproblemgarden.org/op/triangle_free_strongly_regular_graphs) | 0 |  | High |
| [`unions_of_triangle_free_graphs__b`](http://www.openproblemgarden.org/op/unions_of_triangle_free_graphs) | 0 |  | High |
| [`5_flow_conjecture__b`](http://www.openproblemgarden.org/op/5_flow_conjecture) | 0 | 2 | Outstanding |
| [`characterizing_aleph_0_aleph_1_graphs__b`](http://www.openproblemgarden.org/op/characterizing_aleph_0_aleph_1_graphs) | 0 | 2 | High |
| [`decomposing_eulerian_graphs__b`](http://www.openproblemgarden.org/op/decomposing_eulerian_graphs) | 0 | 2 | High |
| [`degenerate_colorings_of_planar_graphs__b`](http://www.openproblemgarden.org/op/degenerate_colorings_of_planar_graphs) | 0 | 2 | High |
| [`graphs_with_a_forbidden_induced_tree_are_chi_bounded__b`](http://www.openproblemgarden.org/op/graphs_with_a_forbidden_induced_tree_are_chi_bounded) | 0 | 2 | High |
| [`m_n_cycle_covers__b`](http://www.openproblemgarden.org/op/m_n_cycle_covers) | 0 | 2 | High |
| [`non_edges_vs_feedback_edge_sets_in_digraphs__b`](http://www.openproblemgarden.org/op/non_edges_vs_feedback_edge_sets_in_digraphs) | 0 | 2 | High |
| [`ramsey_properties_of_cayley_graphs__b`](http://www.openproblemgarden.org/op/ramsey_properties_of_cayley_graphs) | 0 | 2 | High |
| [`reconstruction_conjecture__b`](http://www.openproblemgarden.org/op/reconstruction_conjecture) | 0 | 2 | Outstanding |
| [`strong_5_cycle_double_cover_conjecture__b`](http://www.openproblemgarden.org/op/strong_5_cycle_double_cover_conjecture) | 0 | 2 | High |
| [`the_berge_fulkerson_conjecture__b`](http://www.openproblemgarden.org/op/the_berge_fulkerson_conjecture) | 0 | 2 | Outstanding |
| [`the_bollobas_eldridge_catlin_conjecture_on_graph_packing__b`](http://www.openproblemgarden.org/op/the_bollobas_eldridge_catlin_conjecture_on_graph_packing) | 0 | 2 | High |
| [`the_circular_embedding_conjecture__b`](http://www.openproblemgarden.org/op/the_circular_embedding_conjecture) | 0 | 2 | High |
| [`4_flow_conjecture__b`](http://www.openproblemgarden.org/op/4_flow_conjecture) | 0 | 1 | High |
| [`cycle_double_covers_containing_predefined_2_regular_subgraphs__b`](http://www.openproblemgarden.org/op/cycle_double_covers_containing_predefined_2_regular_subgraphs) | 0 | 1 | High |

Generated 2026-12-01T19:39:26Z.
