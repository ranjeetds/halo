# Gemma confirmation

The pinned Python generator reconstructs the 96 registered in-contract cases locally without authentication. Expected SHA-256 of the serialized cases is 2aff3e3f55bafbbee857162627cef7189fc1578992c4e6233cb2f6ffee0d2037. The evaluator verifies it before loading the model.
Use the official Blackwell Halo 1.3.0 image at digest sha256:828187917641e74394a435d907de31fb69a8d3d579dc8cf974fc009e16f4040c. From the repository root set ADAPTER to the exact local Hub adapter checkout, OUTPUT_DIR to a new directory and run bash research/e021/gemma_release/final-eval.sh. Each arm and seed launches a fresh process. Expected scores are 46/96 and 74/96 for each seed. Greedy decoding and the registered cases are unchanged. Evaluation repetitions share one trained adapter.
