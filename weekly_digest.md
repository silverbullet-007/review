# Weekly Survey Digest – 2026-06-03

This week we have **80** new papers.

## Lidar Semantic Scene Completion (1 papers)

### Exploring Easy Boosts for Lidar Semantic Scene Completion
- **Problem**: Improving lidar semantic scene completion (SSC) performance without complex architectural redesigns.
- **Key Idea**: Using 'free lunch' strategies: endowing input point clouds with semantic pseudo-labels from off-the-shelf segmentors and equipping the input lidar scan with visibility information to distinguish between empty and unknown spaces.
- **Results**: High-quality semantic priors are a primary driver of mIoU gains; visibility information provides a secondary boost; older models become competitive with or outperform state-of-the-art systems.
- **Limitation**: Not explicitly stated

## 3D Scene Reconstruction with Physics Awareness (1 papers)

### SimuScene: Simulation-Ready Compositional 3D Scene Reconstruction from a Single Image
- **Problem**: Reconstructing interactive, simulation-ready 3D scenes from a single image is a critical bottleneck for robotic manipulation; existing methods produce scenes that collapse under physical simulation due to interpenetrating, hovering, or sinking objects.
- **Key Idea**: Putting physics in the loop of shape and layout estimation by using the physics engine as a diagnostic measurement tool during the generative process, converting penetration and support failures into quantitative correction signals.
- **Results**: State-of-the-art performance on physical stability and geometric alignment benchmarks; demonstrated utility in humanoid control and robot-arm manipulation tasks.
- **Limitation**: Not explicitly stated

## Scaling Laws for Neuron Interpretability (1 papers)

### Neuron Populations Exhibit Divergent Selectivity with Scale
- **Problem**: Whether neuron populations within neural networks evolve predictably with scale, extending scaling laws beyond macroscopic observables such as loss.
- **Key Idea**: Observation that Rosetta Neurons follow a sublinear power law in model size, growing in absolute number but occupying a shrinking fraction of total neurons, and exhibit a Neuron Polarization Effect where they become more selective and monosemantic with scale.
- **Results**: Rosetta Neurons follow a sublinear power law in model size, growing in absolute number but shrinking fraction; they become more selective and monosemantic with scale, separating from a growing non-Rosetta population.
- **Limitation**: Not explicitly stated

## Visual Odometry and Depth Estimation (1 papers)

### PixVOD: Pixel-Distributed Direct Visual Odometry and Depth Estimation
- **Problem**: Inefficiency of transmitting raw, redundant, and noisy pixel data off the sensor, motivating a shift toward focal-plane sensor-processors that perform computation within each pixel.
- **Key Idea**: A fully parallelizable form of visual odometry and depth estimation across pixels, where sensor-processors exchange information through Gaussian Belief Propagation (GBP) to achieve consensus about camera motion and infer depth from per-pixel photometric observations and a surface normal prior.
- **Results**: Demonstrates the feasibility of GBP-based pixel-level distributed odometry and depth estimation with keyframe anchoring on-sensor.
- **Limitation**: Not explicitly stated

## Physics Reasoning Benchmark (1 papers)

### NewtPhys: Do Foundation Models Understand Newtonian Physics?
- **Problem**: Existing benchmarks for physics reasoning in foundation models use synthetic or semi-synthetic scenes with low visual fidelity, failing to assess true low-level Newtonian understanding.
- **Key Idea**: Introduce NewtPhys, a 4D physically annotated dataset built from multiview images of real-world scenes with physics-grounded simulations, providing dense fine-grained annotations across timesteps.
- **Results**: Systematic evaluation of 56 VLMs (including 54 open-weight and 2 closed-source frontier models) and 10 VFMs reveals limitations in low-level physics reasoning.
- **Limitation**: Not explicitly stated

## Motion Tracking / Humanoid Control (1 papers)

### Humanoid-GPT: Scaling Data and Structure for Zero-Shot Motion Tracking
- **Problem**: Prior shallow MLP trackers are constrained by scarce data and an agility-generalization trade-off, limiting their ability to track highly dynamic behaviors and generalize to unseen motions.
- **Key Idea**: Scaling both data (2B-frame retargeted corpus) and model capacity (GPT-style Transformer with causal attention) to achieve zero-shot generalization for whole-body motion tracking.
- **Results**: The model establishes a new performance frontier, demonstrating robust zero-shot generalization to unseen tasks while simultaneously tracking highly dynamic and complex motions.
- **Limitation**: Not explicitly stated

## Visual Representation Learning / Binding Problem (1 papers)

### Formalizing the Binding Problem
- **Problem**: It is not known whether current deep learning models learn to exhibit binding information (i.e., which features belong together) for features, despite work showing that Vision Transformers know which patches belong together.
- **Key Idea**: Formalize the binding problem with an information-theoretic approach and introduce a probing method to measure binding information in model representations.
- **Results**: Not explicitly stated (only mentions experiments on ViTs and comparing pre-trained ViTs, but no quantitative results given).
- **Limitation**: Not explicitly stated

## Video Generation Distillation (1 papers)

### AAD-1: Asymmetric Adversarial Distillation for One-Step Autoregressive Video Generation
- **Problem**: State-of-the-art methods using adversarial distillation for one-step autoregressive video generation suffer from motion collapse and training instability, resulting in static videos.
- **Key Idea**: An asymmetric adversarial distillation framework with a causal generator and a bidirectional discriminator, plus a phased training strategy with distribution matching warm-up.
- **Results**: Achieves state-of-the-art performance in one-step autoregressive video generation on VBench.
- **Limitation**: Not explicitly stated

## Autoregressive Video Diffusion (1 papers)

### Video-Mirai: Autoregressive Video Diffusion Models Need Foresight
- **Problem**: In streaming autoregressive video diffusion, causal states that fit the current segment may discard identity, layout, and motion information needed for a consistent future, creating a representation-level planning gap.
- **Key Idea**: Closing the representation-level planning gap by using a frozen foresight encoder to read the completed rollout non-causally and distilling the resulting targets into causal states, without changing causal inference.
- **Results**: Improves a strong Causal-Forcing baseline on 5-second VBench from 83.8 to 84.6 Total Score. On 30-second rollouts, subject consistency improves from 84.9 to 88.5 and background consistency from 90.2 to 91.9.
- **Limitation**: Not explicitly stated

## Embodied Safety Agent (1 papers)

### VLESA: Vision-Language Embodied Safety Agent for Human Activity Monitoring
- **Problem**: Ensuring safety in AI systems that assist humans in physical tasks, where identical actions can be safe or dangerous depending on context (intent-dependent safety).
- **Key Idea**: A framework that monitors human activities from egocentric video and triggers real-time safety interventions when dangerous actions are predicted, using a goal-conditioned safety Q-filter trained via GRPO.
- **Results**: VLESA achieves higher intervention accuracy at the exact ground-truth frame compared to baselines; the GRPO-trained Q-filter improves action safety by over 41 percentage points through goal-conditioned constrained decoding.
- **Limitation**: Not explicitly stated

## Multimodal Tutorial Generation (1 papers)

### Demo2Tutorial: From Human Experience to Multimodal Software Tutorials
- **Problem**: Transforming untrimmed human-computer interaction recordings into structured, multimodal software tutorials for teaching both humans and agents.
- **Key Idea**: A framework that distills human experience (screen recordings and interaction logs) into hierarchical, multimodal tutorials that benefit both human learning and GUI agent planning.
- **Results**: Demo2Tutorial produces high-quality tutorials that surpass human-authored ones and significantly outperform baseline methods, enabling faster human task completion and improved GUI agent planning.
- **Limitation**: Not explicitly stated

## Image Compression for Cloud Robotics (1 papers)

### SEAOTTER: Sensor Embedded Autoencoding with One-Time Transcode for Efficient Reconstruction
- **Problem**: Limited bandwidth and on-device compute resources prevent full utilization of high-resolution visual data captured by low-cost, low-power hardware when transmitted via conventional codecs like JPEG/MPEG; newer codecs like AV1/AVIF improve rate-distortion but demand far more resources for encoding, and recent asymmetric autoencoders add prohibitive decoding cost and use bespoke formats incompatible with standard infrastructure.
- **Key Idea**: A compression framework that combines the compactness of a learned latent with the broad usability of a standard JPEG file, using a learnable JPEG color and quantization transform to enable increased accuracy for perception tasks.
- **Results**: At a compression ratio of 200:1 and compared to AVIF, SEAOTTER achieves 7 times faster encoding, 3.5 times faster decoding, and +8% ImageNet top-1 accuracy, while retaining compatibility with JPEG infrastructure.
- **Limitation**: Not explicitly stated

## Adversarial Training / Robustness (1 papers)

### Adaptive Causal Alignment for High-Confidence Adversarial Training
- **Problem**: High confidence in inverse adversarial training often stems from overfitting to non-causal background correlations rather than intrinsic object semantics, leading to a paradox where high confidence does not guarantee robustness.
- **Key Idea**: Proposes High-Confidence Causally Aligned Training (HICAT), a unified framework that establishes a Semantic Equilibrium by adaptively diagnosing and debiasing context utility while enforcing feature disentanglement.
- **Results**: HICAT consistently improves over matched baselines across diverse architectures (CNNs and ViTs) while significantly reducing the robust generalization gap.
- **Limitation**: Not explicitly stated

## 3D Scene Reconstruction (1 papers)

### GARDEN: Gravity-Aligned Reconstruction of Disentangled ENvironments from RGB images
- **Problem**: Converting multi-view RGB observations into simulation-ready 3D environments remains challenging because current reconstruction pipelines produce monolithic scene representations without explicit physical structure, are defined up to an arbitrary global rotation, and entangle rigid foreground objects with background geometry, hindering stable physical interaction.
- **Key Idea**: Use gravity as a universal physical prior to align the reconstruction to a unified Gravity-View frame, recover object-centric rigid meshes with accurate 6-DoF placement, and remove duplicate object geometry from the background through conditional 3D point classification.
- **Results**: GARDEN improves object placement reliability, disentanglement quality, and rendering-simulation efficiency compared with retrieval-based baselines.
- **Limitation**: Not explicitly stated

## Video Understanding Benchmark (2 papers)

### Benchmarking Visual State Tracking in Multimodal Video Understanding
- **Problem**: Current evaluations of Multimodal Large Language Models (MLLMs) do not adequately assess visual state tracking, which is fundamental to video understanding.
- **Key Idea**: Introduces VSTAT, a video-based benchmark designed to diagnose visual state tracking in MLLMs, requiring continuous perception and integration of events across entire video streams.
- **Results**: State-of-the-art MLLMs perform far below humans and only modestly above answer-prior baselines; MLLMs reason correctly in text but fail at visually perceiving events; agentic approaches do not resolve these failures.
- **Limitation**: Not explicitly stated

### VidMsg: A Benchmark for Implicit Message Inference in Short Videos
- **Problem**: Current video understanding models focus on visible objects and actions but fail to infer the underlying implicit message or purpose in short online videos.
- **Key Idea**: Introducing VidMsg, a benchmark for evaluating implicit message understanding in short, internet-native video clips, with a message-first pipeline for construction and bidirectional message-clip retrieval.
- **Results**: Contemporary video-language and retrieval models often fail on VidMsg because the task requires pragmatic inference, integration of contextual cues, and discrimination among semantically close messages. VidVec-Msg improves message-oriented retrieval but leaves substantial headroom.
- **Limitation**: Not explicitly stated

## 3D Scene Completion (1 papers)

### PatchScene: Patch-based Voxel Diffusion for Large-Scale Scene Completion
- **Problem**: Large-scale LiDAR scene completion, particularly generating fine-grained geometry and ensuring coherent reconstruction across spatial and temporal scales.
- **Key Idea**: A patch-based voxel diffusion paradigm that explicitly generates fine-grained geometry within localized 3D regions, combined with a confidence-guided spatio-temporal fusion mechanism and an Annular-Flow diffusion strategy.
- **Results**: State-of-the-art performance across all standard metrics on SemanticKITTI, surpassing previous approaches in geometric accuracy and temporal consistency; model trained on 20 m LiDAR ranges generalizes effectively to 50 m scenes without retraining.
- **Limitation**: Not explicitly stated

## Unpaired Visual Editing with Flow Matching (1 papers)

### Bootstrap Your Generator: Unpaired Visual Editing with Flow Matching
- **Problem**: Training generative models for image editing typically requires massive datasets of paired examples, which limits scalability, especially for video editing where collecting paired data is prohibitively expensive.
- **Key Idea**: A general framework for unpaired training of flow matching editing models that leverages the base model's knowledge without any external signal.
- **Results**: State-of-the-art results on challenging data-scarce image and video editing scenarios; effectively generalizes to unseen domains and outperforms supervised baselines trained on millions of samples.
- **Limitation**: Not explicitly stated

## 3D Gaussian Splatting Compression (1 papers)

### SparseStreet: Sparse Gaussian Splatting for Real-Time Street Scene Simulation
- **Problem**: Existing 3D Gaussian Splatting methods for street scene reconstruction require massive numbers of Gaussian primitives to capture fine details, leading to prohibitive storage costs and slow rendering speeds.
- **Key Idea**: A general compression framework that systematically removes low-contributing Gaussian primitives while preserving visually critical regions, and applies background compression to reduce redundancy in static regions.
- **Results**: Achieves up to 80% compression ratio with minimal quality degradation, enabling resource-efficient, high-fidelity dynamic scene reconstruction.
- **Limitation**: Not explicitly stated

## Multi-Objective Optimization (1 papers)

### MAdam: Metric-Aware Multi-Objective Adam
- **Problem**: Multi-objective optimization (MOO) solvers hand their reconciled directions to Adam, which introduces two systematic gaps: weighting mismatch (Adam's second-moment denominator entangles the preference vector with gradient statistics, collapsing distinct Pareto trade-offs) and geometric mismatch (Adam's adaptive metric distorts the Euclidean geometry MOO solvers assume).
- **Key Idea**: Introducing MAdam, a drop-in wrapper that preconditions the reconciled direction by the preference-conditioned curvature of the scalarized objective, so that on this whitened input, Adam's second moment collapses to identity and the realized update is governed by the preference-conditioned metric.
- **Results**: Across multi-task learning, Pareto-front recovery, physics-informed neural networks, and medical imaging, MAdam consistently improves over Adam for every solver family.
- **Limitation**: Not explicitly stated

## Medical Image Denoising (1 papers)

### An Attention-Based Denoising Model for Diffusion Weighted Imaging
- **Problem**: Diffusion-weighted imaging (DWI) requires long acquisition time; reducing scan time increases noise, and magnitude reconstruction introduces signal-dependent Rician noise that is challenging for conventional convolution-based methods.
- **Key Idea**: A noise-aware attention-driven denoising framework integrating hierarchical Swin Transformer window attention with transformer-based multi-dimensional gated refinement for DWI restoration.
- **Results**: Mean PSNR of 33.69 dB and SSIM of 0.8539 across noise levels from 1% to 15%, with stable behavior under severe noise conditions.
- **Limitation**: Not explicitly stated

## Surgical Navigation / Orthopedic Guidance (1 papers)

### Electromagnetic Navigation for Femoral Osteotomy Using High-Accuracy X-ray-to-CT Registration
- **Problem**: Accurate execution of preoperative plans in corrective femoral osteotomies remains challenging; current techniques are limited by variable accuracy, invasiveness, and radiation exposure.
- **Key Idea**: An integrated electromagnetic tracking (EMT)-based navigation system that couples CT-based preoperative planning with one-time intraoperative C-arm calibration and accurate X-ray-to-CT registration from two fluoroscopic images, enabling real-time, fluoroscopy-free EMT navigation.
- **Results**: EMT guidance significantly outperformed free-hand execution in total angular error (3.05° ± 0.75° vs. 6.32° ± 2.36°, p=0.031); no EMT-guided trials exceeded the >5° clinical threshold, while free-hand produced 4 outliers of 6 trials; statistical equivalence to PSI for total angular (p ≤ 0.02) and total translational (p=0.048) errors.
- **Limitation**: Not explicitly stated

## Spatial Intelligence Benchmark for Multimodal LLMs (1 papers)

### OVO-S-Bench: A Hierarchical Benchmark for Streaming Spatial Intelligence in Multimodal LLMs
- **Problem**: Existing benchmarks for multimodal agents either evaluate offline over full videos or target events rather than spatial structure, lacking a benchmark for streaming spatial intelligence from continuous egocentric streams.
- **Key Idea**: Introduces OVO-S-Bench, a fully human-annotated benchmark for streaming spatial intelligence with hierarchical questions spanning four levels of abstraction.
- **Results**: Gemini-3.1-Pro achieves 59.2 vs. human experts at 86.6, a 27-point gap; allocentric mapping is the dominant bottleneck. Streaming and spatially fine-tuned MLLMs underperform their own backbones; chain-of-thought reasoning amplifies spatial errors when ungrounded.
- **Limitation**: Not explicitly stated

## Self-Supervised Learning for 3D Medical Imaging (1 papers)

### CoralBay: A Self-Supervised CT Foundation Model
- **Problem**: Medical imaging modalities like CT scans are inherently three-dimensional and differ fundamentally from natural images in structure and semantics, and 2D pre-training does not adequately model volumetric modalities.
- **Key Idea**: A self-distillation framework that extends DINO by using a hierarchical 3D Swin backbone and applying self-distillation to concatenated multi-scale features for data-efficient self-supervised learning of rich spatial representations.
- **Results**: Transfers effectively to a wide range of downstream radiological tasks, demonstrating strong and consistent performance across diverse anatomical targets.
- **Limitation**: Not explicitly stated

## Multi-Encoder Vision-Language Model Analysis (1 papers)

### Beyond Encoder Accumulation: Measuring Encoder Roles in Multi-Encoder VLMs
- **Problem**: Large vision-language models (LVLMs) lack tools to understand how diverse encoders interact under joint training, and parameter-efficient encoder configurations remain hard to identify before training.
- **Key Idea**: Re-examine encoder roles under joint training by retraining all 31 non-empty subsets of five common vision encoders, introducing Capacity-Necessity decomposition and pre-projector rank analysis.
- **Results**: Retraining reveals encoder rankings different from masking on a fixed checkpoint; pairing two highest-Capacity encoders is suboptimal, while a high-Capacity anchor with an adaptive complement matches the full five-encoder model; adding further encoders yields marginal gains; per-encoder pre-projector effective rank explains residual score variation.
- **Limitation**: Not explicitly stated

## 3D Scene Representation and Rendering (1 papers)

### MLP Splatting: Object-Centric Neural Fields
- **Problem**: Existing 3D representations like 3D Gaussian Splatting and Neural Radiance Fields achieve photorealistic novel-view synthesis but lack the ability to easily decompose scene elements into a few primitives for object-level manipulation without additional segmentation or grouping.
- **Key Idea**: Modeling each scene primitive as an independent compact MLP with localized spatial support that predicts radiance and opacity, enabling object-centric decomposition and interactive editing.
- **Results**: Substantially lower memory usage (1/15×) and faster rendering (3×) compared to state-of-the-art semantic 3DGS methods.
- **Limitation**: Not explicitly stated

## Multi-Object Tracking and Segmentation (1 papers)

### Seg2Track++: Probabilistic Track Validation and Data Association for Multi-Object Tracking and Segmentation
- **Problem**: Foundation models like SAM2 have strong zero-shot segmentation but their direct application to Multi-Object Tracking and Segmentation (MOTS) is limited by unreliable track association and false-positive propagation.
- **Key Idea**: A framework that integrates instance segmentation with SAM2 and a novel track management module to perform zero-shot MOTS with enhanced temporal consistency.
- **Results**: Improved identity preservation, reduced false-positive propagation, and robust track management without fine-tuning.
- **Limitation**: Not explicitly stated

## Multimodal Interaction Model (1 papers)

### DyaPlex: Full-Duplex Speech-Motion Model for Dyadic Interaction
- **Problem**: Capturing the continuous and reciprocal nature of human communication in dyadic interaction, enabling an agent to simultaneously perceive and generate both speech and physical motion in a streaming fashion.
- **Key Idea**: Leveraging the strong priors of a foundational full-duplex speech model and integrating a novel motion pathway to achieve fully synchronized multi-modal interaction.
- **Results**: Establishes new state-of-the-art performance across both monadic and dyadic human interaction benchmarks.
- **Limitation**: Not explicitly stated

## Multimodal Alignment Analysis (1 papers)

### Visual Instruction Tuning Aligns Modalities through Abstraction
- **Problem**: How visual features are embedded into the layer-wise hierarchy of abstractions of a Large Language Model (LLM) during visual instruction tuning.
- **Key Idea**: Visual instruction tuning primarily serves as a bridge, embedding visual features directly into the intermediate semantic layers of the LLM, bypassing early unimodal processing layers, and aligning visual features with pre-existing textual ones by extending and strengthening the existing abstraction phase.
- **Results**: Fine-tuning extends and strengthens the existing abstraction phase, aligning visual features with textual ones; restricting fine-tuning to intermediate layers preserves performance on vision-centric benchmarks while reducing training time.
- **Limitation**: Not explicitly stated

## Dexterous Manipulation and Video-Action Generation (1 papers)

### Unified Video-Action Joint Denoising for Dexterous Action and Data Generation
- **Problem**: Aligning video foundation models with robot actions for dexterous manipulation, where existing formulations narrow the aligned prior into an observation-conditioned policy distribution over future actions.
- **Key Idea**: Modeling the joint space of interaction videos and executable hand trajectories under multiple conditioning regimes to keep the distribution broader.
- **Results**: Donk improves dexterous trajectory accuracy, preserves strong video fidelity, and produces smooth text-conditioned action rollouts under the same unified training recipe.
- **Limitation**: Not explicitly stated

## Video Understanding Adaptation (1 papers)

### Where Do We (Not) Need Temporal Context in Low-Resource Video Task Adaptation?
- **Problem**: The paper addresses the lack of systematic comparison between parameter-efficient fine-tuning (PEFT) methods applied to video understanding, specifically regarding how temporal context should be distributed across backbone, PEFT, and probe components.
- **Key Idea**: A systematic study of model adaptation strategies for video understanding, focusing on the allocation of temporal context across different model components in low-resource settings.
- **Results**: Provides new insights into PEFT and probing across settings and demonstrates the importance of temporal context allocation for effective video adaptation.
- **Limitation**: Not explicitly stated

## Generative Models for Medical Imaging / 4D Mesh Synthesis (1 papers)

### Conditional Latent Diffusion Model with Fourier-based Motion Modelling for Virtual Population Synthesis
- **Problem**: Generation of virtual populations of anatomies for in-silico trials of medical devices, specifically cardiovascular applications where virtual anatomy is represented as 3D+t meshes. Existing mesh generators focus on static anatomy and sequence models lack explicit periodicity.
- **Key Idea**: A conditional generative framework (4D F-MeshLDM) that combines a convolutional mesh VAE, a structural latent space parameterizing motion using a truncated Fourier series, and a diffusion prior over Fourier coefficient tokens to enable controllable synthesis of 3D+t cardiac mesh sequences.
- **Results**: 4D F-MeshLDM outperforms state-of-the-art baselines in anatomical fidelity and achieves near-zero cycle closure error. Generated cohorts accurately preserve clinical functional indices.
- **Limitation**: Not explicitly stated

## Hyperspectral Imaging Dataset and Benchmark (1 papers)

### TeX-1500: A Paired Real-World LWIR Hyperspectral Dataset and Benchmark for Temperature-Emissivity-Texture Decomposition
- **Problem**: Lack of paired LWIR HSI-TeX supervision has limited learning-based temperature-emissivity-texture decomposition.
- **Key Idea**: Introduction of TeX-1500, a large-scale paired LWIR HSI-TeX dataset and benchmark for supervised HSI-to-TeX decomposition.
- **Results**: Experiments on held-out DARPA IH pushbroom scenes and zero-/few-shot transfer to FTIR scenes show that TeX-1500 provides usable paired supervision and a measurable benchmark.
- **Limitation**: Not explicitly stated

## rPPG Morphology Analysis (1 papers)

### Template Collapse and Information-Theoretic Limits in Camera rPPG Pulse Morphology Restoration
- **Problem**: Whether single-cycle waveform morphology encoding arterial stiffness biomarkers is recoverable from consumer face camera remote photoplethysmography (rPPG) measurements.
- **Key Idea**: Introducing cross-subject Pearson r to distinguish subject-specific recovery from template collapse, and demonstrating that no discriminative morphological structure is extractable from single-cycle rPPG by the encoder families tested.
- **Results**: No architecture recovered subject-specific morphology (cross-subject r range 0.773--0.9999; ground-truth ceiling 0.601). SupCon converged to log N = 4.844. VAE decoder restored population-level harmonic content (H2/H1: 0.310 output vs. 0.275 input), generalizing zero-shot to UBFC (r = +0.708); directional hallucination gap p = 0.150.
- **Limitation**: Not explicitly stated

## Vision Representation Analysis (1 papers)

### Beyond Compression: Quantifying Spectral Accessibility in Vision Representations
- **Problem**: It remains unclear how learned projection layers in vision-language models alter the structure of visual information.
- **Key Idea**: Introduces Residual Spectral Loss (RSL) to measure changes in representation through spatial-frequency accessibility, isolating effects beyond dimensionality reduction.
- **Results**: Spectral accessibility follows a non-monotonic trajectory across depth, peaking at intermediate layers. CLIP's learned projection is spectrally neutral (changes explained by compression), while DINOv2's [CLS] pooling induces a structured loss across the spectrum.
- **Limitation**: Not explicitly stated

## Multilingual Adversarial Robustness and Safety Alignment (1 papers)

### Exploring Adversarial Robustness and Safety Alignment in Multilingual Multi-Modal Large Language Models
- **Problem**: Adversarial robustness and multimodal safety in multilingual settings are underexplored; prior work focuses on English-centric tasks.
- **Key Idea**: Systematic study of adversarial robustness and multimodal safety across 12 languages, revealing cross-lingual transferability of adversarial attacks and the phenomenon of 'safety-by-failure' in low-resource languages.
- **Results**: Adversarial images optimized in one language transfer to others; languages with stronger linguistic grounding more often elicit unsafe responses from text; English typographic content is reliably recognized, non-English scripts rarely parsed; lower-resource languages appear safer due to comprehension failures ('safety-by-failure'); Qwen3-VL with deeper multilingual training shows genuine cross-lingual safety.
- **Limitation**: Not explicitly stated

## Multi-Concept LoRA Composition (1 papers)

### Training-Free Multi-Concept LoRA Composition with Prompt-Aware Weighting
- **Problem**: Extending LoRA-based personalization to multi-concept customization is challenging; naive combination of multiple LoRA weights or outputs leads to interference among concepts, degraded visual quality, and reduced fidelity to reference images.
- **Key Idea**: Optimally combining outputs of multiple LoRA modules using a prompt-aware importance weighting strategy that weights each LoRA according to the semantic influence of its trigger words in the target prompt.
- **Results**: Consistent improvements over existing state-of-the-art methods in visual quality, identity preservation, and compositionality; qualitative evaluations (LLM-based and user study) validate effectiveness and align with quantitative metrics.
- **Limitation**: Not explicitly stated

## Sign Language Understanding Evaluation (1 papers)

### SLU-2K: A Question-Based Benchmark for Semantic Evaluation of Sign Language Translation
- **Problem**: Current Sign Language Translation (SLT) evaluation metrics (e.g., BLEU, ROUGE) reward lexical overlap but do not directly measure semantic understanding, which is crucial for assistive technology.
- **Key Idea**: Shift focus from SLT to Sign Language Understanding (SLU) by evaluating systems on their ability to correctly recover key semantic aspects from input video via question-answering.
- **Results**: Multimodal Large Language Models (MLLMs) achieve near-random performance; state-of-the-art translation systems (MMSTL, SpaMo) achieve 56.7% to 75.2% accuracy, indicating a substantial semantic gap.
- **Limitation**: Not explicitly stated

## Eye Tracking Dataset (1 papers)

### AmbientEye: A Dataset for Pupil Segmentation under Natural Ambient Infrared Illumination
- **Problem**: Existing eye-tracking systems rely on active infrared (IR) illumination, which creates practical barriers to all-day outdoor use due to power consumption. The paper investigates whether passive IR cameras alone, without any active IR light source, can enable reliable pupil detection in unconstrained outdoor environments where ambient sunlight serves as the sole illumination source.
- **Key Idea**: Introduces AmbientEye, a large-scale dataset of eye images captured outdoors under natural sunlight, to benchmark pupil segmentation in ambient-light settings and highlight the performance gap compared to controlled IR illumination.
- **Results**: Pupil segmentation performance dropped from 0.928 on controlled IR datasets to 0.767 on AmbientEye, highlighting the challenge of the ambient-light setting.
- **Limitation**: Not explicitly stated

## Real-time Object Detection and Vision Models (1 papers)

### Ultralytics YOLO26: Unified Real-Time End-to-End Vision Models
- **Problem**: Existing YOLO detectors rely on non-maximum suppression at inference, carry heavy detection heads due to Distribution Focal Loss, require long training schedules, and can leave the smallest objects without positive label assignments.
- **Key Idea**: A unified real-time vision model family that addresses these limitations through coordinated architecture and training advances, including native NMS-free end-to-end inference, removal of DFL, and a new training pipeline.
- **Results**: YOLO26 achieves 40.9-57.5 mAP on COCO at 1.7-11.8 ms T4 TensorRT latency; YOLOE-26x reaches 40.6 AP on LVIS minival under text prompting.
- **Limitation**: Not explicitly stated

## Few-step Distillation for Visual Generative Models (1 papers)

### Qwen-Image-Flash: Beyond Objective Design
- **Problem**: Few-step distillation for accelerating visual generative models has largely focused on distillation objectives, neglecting the training recipe that shapes student performance.
- **Key Idea**: Revisiting few-step distillation from a complementary perspective, focusing on the training recipe (data composition, teacher guidance, and task mixture) rather than just distillation objectives.
- **Results**: Empirical analysis reveals non-obvious behaviors that motivate the development of Qwen-Image-Flash; results suggest effective few-step distillation requires principled organization of the broader training pipeline beyond objective design.
- **Limitation**: Not explicitly stated

## Adversarial Defense for Vision-Language Models (1 papers)

### Beyond False Stability: High-Noise Drift Gating for Test-Time Adversarial Defenses in Vision-Language Models
- **Problem**: Vision-language models like CLIP are vulnerable to adversarial attacks, and existing test-time defenses improve robustness but often degrade clean accuracy, yielding an unfavorable clean-robust trade-off.
- **Key Idea**: Identifying an underexplored noise-regime transition in CLIP's representation space where, beyond the weak-noise regime, adversarial representations become markedly more unstable than clean ones, providing a clearer separation signal. This is used to design a training-free, plug-in drift-gated mechanism that triggers existing test-time defenses only when adversarial-like instability is detected.
- **Results**: On eight fine-grained datasets, mean clean+adversarial accuracy rises from 65.7% to 71.4% for counterattack defenses and 68.4% to 73.2% for noise-anchoring; on ImageNet and four shifted variants, from 56.1% to 66.2% and 62.1% to 67.6%.
- **Limitation**: Not explicitly stated

## Text-to-Image Generation Analysis (1 papers)

### Text-to-Image Models Need Less from Text Encoders Than You Think
- **Problem**: Whether text-to-image models actually exploit the rich contextual information encoded in text embeddings beyond individual word meanings and word order.
- **Key Idea**: Text-to-image diffusion transformer-based models rely primarily on two aspects of text representations: merging of adjacent tokens into word representations and word order via positional embeddings, not on full contextual information.
- **Results**: The bag of position-tagged words representation achieved visual quality and text fidelity on par with full text embedding-guided generation.
- **Limitation**: Not explicitly stated

## Adversarial Robustness of Multi-modal LLMs (1 papers)

### Investigating Adversarial Robustness of Multi-modal Large Language Models
- **Problem**: Multi-modal Large Language Models (MLLMs) are vulnerable to visual adversarial perturbations due to the expanded attack surface from incorporating visual inputs through a vision encoder (e.g., CLIP). Prior defenses that enforce strict alignment to CLIP's embedding space limit achievable robustness.
- **Key Idea**: A systematic investigation of adversarial robustness in MLLMs, introducing a diagnostic CLIP-alignment protocol to predict effective robust vision encoders, and showing that large-scale multimodal adversarial pretraining is critical for strong robustness transfer.
- **Results**: End-to-end multimodal training with robust encoders yields average gains of 28 CIDEr points on captioning and 11.7% VQA accuracy under strong adversarial attacks compared to constrained plug-and-play baselines. End-to-end adversarial training from a robust backbone adds 1.9 CIDEr points and 4.3% VQA accuracy. Test-time stochastic transformations elevate adversarial performance of non-robust MLLMs to levels comparable with robust models. Robust models substantially reduce toxic generation under white-box visual jailbreak attacks.
- **Limitation**: Not explicitly stated

## Human-Robot Interaction Tracking (1 papers)

### Face versus Body Tracking for Human-Robot Interaction: An Egocentric Dataset
- **Problem**: State-of-the-art computer vision models are optimized for surveillance or autonomous driving, not for the egocentric challenges faced by social robots in human-robot interaction, such as humans bouncing, obstructing each other, or leaving the frame, leading to frequent identity switches that disrupt interaction.
- **Key Idea**: Introduces a novel, custom-annotated egocentric dataset collected via the Furhat robot to capture complex social dynamics, and systematically evaluates face versus body tracking, extended spatial memory, and appearance re-identification (ReID) to improve tracking stability.
- **Results**: Increasing spatial memory mitigates prolonged occlusions but fails on complex dynamic events; integrating ReID improves body tracking stability but causes facial IDSW to spike due to profile angle sensitivity; the optimized pipeline reduces IDSW by 49%.
- **Limitation**: Not explicitly stated

## Multilingual Medical VQA Benchmark (1 papers)

### Does Language Shift Break Medical Vision-Language Models? Indonesian Radiology Visual Question Answering Case Study
- **Problem**: Medical VLMs are typically evaluated on English radiology VQA benchmarks, leaving their robustness under non-English clinical language largely unexplored.
- **Key Idea**: Introduces IndoRad-VQA, an Indonesian adaptation of VQA-RAD, to assess whether medical VLMs retain radiology reasoning ability when questions are asked in Bahasa Indonesia.
- **Results**: A performance gap of 8 to 25 percent between English and Indonesian settings, depending on the evaluation metric. Strong performance on English medical VQA benchmarks does not necessarily translate to robust behavior in Indonesian clinical contexts.
- **Limitation**: Not explicitly stated

## Onboard Satellite Methane Detection (1 papers)

### A Fast Methane Detection Pipeline on Board Satellites Based on Mag1c-SAS and LinkNet
- **Problem**: Traditional methane detection methods are too computationally demanding for resource-limited onboard hardware, and existing hyperspectral missions only capture areas manually targeted by operators, missing potential events of interest.
- **Key Idea**: Accelerating methane detection by focusing on efficient, low-power algorithms, including a faster variant of the Mag1c algorithm (Mag1c-SAS) and integration with a lightweight machine learning model (LinkNet) for noise reduction.
- **Results**: Mag1c-SAS operates ~80x faster than original Mag1c, providing visually similar but noisier results. When paired with LinkNet, it reduces noise, achieving AUPRC score improvements of over 30 pp on EMIT-MSeg compared to baseline Mag1c, and an F1 score on STARCOP ~4 pp higher.
- **Limitation**: Not explicitly stated

## Image Compressive Sensing (1 papers)

### Beyond Single Solution: Multi-Hypothesis Collaborative Deep Unfolding Network for Image Compressive Sensing
- **Problem**: Existing deep unfolding networks for compressive sensing confine inference to a single solution space, neglecting the ill-posed nature of CS that permits multiple plausible candidate hypotheses.
- **Key Idea**: Explicitly model and leverage multiple hypotheses by jointly optimizing across diverse solution spaces within a deep unfolding framework.
- **Results**: The proposed CS method outperforms existing CS networks.
- **Limitation**: Not explicitly stated

## Color Image Recognition via Matrix Factorization (1 papers)

### Graph Regularized Non-negative Reduced Biquaternion Matrix Factorization for Color Image Recognition
- **Problem**: Existing non-negative reduced biquaternion matrix factorization (NRBMF) focuses on reconstruction accuracy and does not exploit the local geometric structure of image data, which may limit the discriminative ability of learned low-dimensional features.
- **Key Idea**: Incorporating a graph Laplacian regularizer into the reduced biquaternion coefficient matrix to encourage nearby samples in the original space to have similar representations in the learned feature space, while retaining non-negativity-preserving property.
- **Results**: The proposed GNRBMF model achieves competitive or superior recognition performance in some tested settings.
- **Limitation**: Not explicitly stated

## Semi-supervised Multi-modal Crowd Counting (1 papers)

### A Benchmark for Semi-supervised Multi-modal Crowd Counting
- **Problem**: The paper addresses the lack of a benchmark for semi-supervised multi-modal crowd counting, which is an unexplored task.
- **Key Idea**: Constructing the first benchmark for semi-supervised multi-modal crowd counting, including a standardized protocol and evaluation of diverse baselines.
- **Results**: Not explicitly stated
- **Limitation**: Not explicitly stated

## Visual Programming Benchmark (1 papers)

### TurtleAI: Benchmarking Multimodal Models for Visual Programming in Turtle Graphics
- **Problem**: Current vision-language models (VLMs) perform poorly on education-oriented visual programming tasks, and the factors limiting their performance are unclear.
- **Key Idea**: Introduces TurtleAI, a benchmark of 823 tasks from real-world Turtle Graphics visual programming, and proposes a data generation technique using a small set of seed samples to fine-tune VLMs.
- **Results**: Most VLMs achieve success rates below 30%; fine-tuning Qwen2-VL-72B on synthetic data yields an improvement of about 20% on real-world tasks.
- **Limitation**: Not explicitly stated

## One-shot Skeleton Action Recognition (1 papers)

### SkelHCC: A Hyperbolic CLIP-Driven Cache Adaptation Framework for Skeleton-based One-Shot Action Recognition
- **Problem**: Skeleton-based action recognition in the one-shot setting, where only a single labeled exemplar is available for each novel action, is challenging due to the need to capture hierarchical and compositional structure of human motion while aligning with high-level action semantics under extreme data scarcity.
- **Key Idea**: A unified skeleton hyperbolic CLIP-driven cache adaptation framework that embeds skeleton sequences and action language into a shared hyperbolic space to naturally encode the joint-part-body hierarchy, and integrates a training-free LLM-guided multi-granularity voting cache for efficient one-shot adaptation.
- **Results**: Consistently outperforms state-of-the-art methods on the three datasets.
- **Limitation**: Not explicitly stated

## Visual Reasoning with World Models and LLMs (1 papers)

### World Models Meet Language Models: On the Complementarity of Concrete and Abstract Reasoning
- **Problem**: Determining when visual simulation (concrete reasoning) is useful, whether a rollout is credible, and how it should influence the final answer in tasks requiring prediction from static visual observations.
- **Key Idea**: Formulating controlled concrete reasoning where a model learns to invoke, verify, and integrate visual future simulation alongside abstract reasoning, and proposing Privileged-Future On-Policy Self-Distillation (PF-OPSD) to train the model using ground-truth future videos as privileged context.
- **Results**: PF-OPSD outperforms baseline by 10.6% on VRQABench and 10.9% on OpenWorldQA, while increasing robustness to noisy or conflicting rollouts.
- **Limitation**: Not explicitly stated

## Continual Learning for Robotic Manipulation (1 papers)

### PHASER: Phase-Aware and Semantic Experience Replay for Vision-Language-Action Models
- **Problem**: Catastrophic forgetting in Vision-Language-Action (VLA) models when continuously acquiring novel skills in open-ended environments, and the inadequacy of naive uniform experience replay which under-samples causally critical sub-skills and overlooks varying forgetting across historical tasks.
- **Key Idea**: A phase-centric capacity allocation to guarantee equal memory support for all sub-skills, coupled with a multi-modal interference routing strategy that dynamically prioritizes historical phases at high risk of forgetting.
- **Results**: PHASER yields substantial empirical improvements, increasing ASR by up to 31% over matched-budget ER and achieving an 87.8% final ASR on the LIBERO-Goal CL setting.
- **Limitation**: Not explicitly stated

## 3D Semantic Occupancy Prediction (1 papers)

### UnsOcc: 3D Semantic Occupancy Prediction in Unstructured Scene via Rendering Fusion
- **Problem**: Unstructured scenes present challenges for autonomous driving, as irregular obstacles and sparse scene layouts undermine traditional perception methods like 3D object detection. Directly applying 3D semantic occupancy prediction to unstructured scenes is challenging due to scene sparsity hindering cross-modal fusion and severe long-tail distribution degrading prediction performance.
- **Key Idea**: A multi-modal 3D semantic occupancy prediction framework, UnsOcc, that improves robustness in unstructured environments via a rendering-based fusion module (RenderFusion) and a detail-aware auxiliary supervision method (GSRefinement) based on Gaussian Splatting.
- **Results**: Extensive experiments on both the open-pit mine dataset and the nuScenes dataset demonstrate that the method significantly outperforms existing state-of-the-art approaches.
- **Limitation**: Not explicitly stated

## Latent Diffusion Analysis (1 papers)

### Diffusing in the Right Space: A Systematic Study of Latent Diffusability
- **Problem**: The problem is that better reconstruction quality of a visual tokenizer does not necessarily lead to better generation quality in latent diffusion models, and it is unclear which latent properties are most predictive of downstream generation quality and whether such conclusions generalize across different settings.
- **Key Idea**: The core idea is to systematically study latent diffusability by training a large collection of tokenizers with diverse strategies and evaluating them with multiple diffusion backbones, identifying latent properties that consistently correlate with generation quality, and introducing a new metric called Velocity Irreducible Variance (VIV).
- **Results**: The analysis identifies several latent properties that consistently correlate with generation quality and exhibit strong generalization across experimental settings. VIV is shown to be one of the most stable predictors of generation quality.
- **Limitation**: Not explicitly stated

## Spatial Reasoning in MLLMs (1 papers)

### Eliciting Complex Spatial Reasoning in MLLMs through Wide-Baseline Matching
- **Problem**: Current multimodal large language models (MLLMs) lack systematic evaluation and training frameworks for wide-baseline matching (WBM), which requires integrating geometric understanding, viewpoint changes, fine-grained perception, and occlusion reasoning.
- **Key Idea**: Introducing ReasonMatch-Bench, a benchmark for WBM, and Dynamic Correspondence Reinforcement Learning (DCRL) to improve WBM training through verifiable rewards without explicit chain-of-thought supervision.
- **Results**: DCRL substantially improves ReasonMatch-Bench and transfers to related spatial benchmarks, while maintaining general visual understanding performance with modest gains on several benchmarks.
- **Limitation**: Not explicitly stated

## Visual Token Pruning for VLMs (1 papers)

### When Attention Collapses: Stage-Aware Visual Token Pruning from Structure to Semantics
- **Problem**: Vision-Language Models (VLMs) suffer from significant computational overhead during inference, and existing visual token pruning methods that rely on initial attention scores cause high attention scores to collapse onto semantically similar regions, reducing feature diversity and discarding vital contextual details.
- **Key Idea**: A two-stage visual token pruning framework that explicitly decouples the pruning process into structure and semantics stages to mitigate attention collapse and preserve feature diversity.
- **Results**: Extensive evaluations demonstrate that STS mitigates redundancy caused by attention-based selection, improving both structural diversity and fine-grained task alignment of preserved visual tokens.
- **Limitation**: Not explicitly stated

## 3D Object Detection Post-processing (1 papers)

### Learned Non-Maximum Suppression for 3D Object Detection
- **Problem**: Heuristic non-maximum suppression (NMS) in LiDAR-based 3D object detection is suboptimal for filtering dense and overlapping proposals, especially for small and infrequent classes.
- **Key Idea**: Replace heuristic NMS with learned filtering modules that leverage relations among detections using transformer-based attention or localized message passing.
- **Results**: Both approaches improve mAP, NDS, and true positive quality compared to CircleNMS, particularly for small and infrequent classes, with minimal computational overhead.
- **Limitation**: Not explicitly stated

## Medical Image Segmentation (1 papers)

### Efficient Transformer-Based Localized Patch Sampling for Choroid Plexus Segmentation in Multiple Sclerosis
- **Problem**: Manual segmentation of the lateral ventricle choroid plexus (LVCP) is highly tedious, restricting its use in broad clinical trials and longitudinal assessments for multiple sclerosis.
- **Key Idea**: A SwinUNETR-driven pipeline that leverages targeted intra- and peri-ventricular small patch sampling to automatically segment the LVCP in MS from both standalone and multi-modal MRI inputs.
- **Results**: On the extended test set, SwinUNETR achieved mean DSC of 0.868 (95% CI: 0.863-0.872) with MPRAGE and FLAIR combined, significantly outperforming UXNET (DSC: 0.858, p<0.0001). With standalone FLAIR, SwinUNETR maintained high DSC of 0.863, while UXNET's HD95 worsened (1.86 vs. 3.00 mm). Computational load reduced by 99% (91.8 vs. 22,080 GFLOPs).
- **Limitation**: Not explicitly stated

## Reasoning Segmentation (1 papers)

### CR-Seg: Attention-Guided and CoT-Enhanced Coarse-to-Refined Reasoning Segmentation
- **Problem**: Existing reasoning segmentation methods suffer from difficult cross-modal alignment when using learned semantic tokens, or lose holistic response semantics when using explicit spatial prompts such as bounding boxes.
- **Key Idea**: A two-stage coarse-to-refined framework that uses attention maps for coarse localization and Chain-of-Thought reasoning to improve consistency between reasoning and segmentation.
- **Results**: Extensive experiments demonstrate the effectiveness of CR-Seg.
- **Limitation**: Not explicitly stated

## Human Attention Modeling / Saliency Prediction (1 papers)

### Attend to Anything: Foundation Model for Unified Human Attention Modeling
- **Problem**: Existing human attention (saliency) modeling methods are highly fragmented across modalities, scenes, and task formulations, leading to scene-dependent and task-specific models that fail to generalize in real-world applications.
- **Key Idea**: A multi-modal foundation model that unifies attention modeling across various image, video, and audio-visual tasks and scenes by reformulating attention as a cognitive entailment relationship organized in a general-to-specific hierarchy, implemented through language prompts with hierarchical embeddings in hyperbolic space, and adopting a fluid-dynamics perspective for video attention.
- **Results**: AAM consistently outperforms state-of-the-art methods by an average of 6% across various scenarios, and achieves approximately a 4× speedup in video inference.
- **Limitation**: Not explicitly stated

## Spatio-Temporal Video Grounding (1 papers)

### Knowledge-Preserved Model Tuning in Null-Space for Robust Spatio-Temporal Video Grounding
- **Problem**: Existing spatio-temporal video grounding methods focus on high-quality inputs and neglect the widespread presence of low-quality videos in real-world scenarios; tuning methods like LoRA disrupt pre-trained knowledge when adapting to degraded inputs.
- **Key Idea**: Exploiting the geometric property that adding vectors within the null-space of frozen weights to the layer input does not affect the output, enabling selective injection of learnable residuals that are invisible to the pre-trained backbone for high-quality inputs while restoring low-quality inputs.
- **Results**: NST outperforms state-of-the-art methods on the Mixed-Quality benchmark.
- **Limitation**: Not explicitly stated

## Embodied Navigation Memory (1 papers)

### EvoMemNav: Efficient Self-Evolving Fine-Grained Memory for Zero-Shot Embodied Navigation
- **Problem**: Existing memory methods for zero-shot embodied navigation either discard fine-grained visual evidence and accumulate noise (detector-centric scene graphs) or are computationally prohibitive (3D reconstruction-based methods).
- **Key Idea**: A self-evolving, fine-grained memory framework that preserves raw views as first-class memory in a Visual-Semantic Memory Graph (VSMGraph) with a room-view-object hierarchy, and uses reflection-driven write-back to update environmental knowledge.
- **Results**: Consistent gains in SR/SPL, with better multi-instance disambiguation, fewer premature stops, and stronger zero-shot generalization.
- **Limitation**: Not explicitly stated

## PCB Defect Detection (1 papers)

### Structure-Guided Mixed Masked Pretraining and Spatial Continuity Regularization for Printed Circuit Board Defect Detection
- **Problem**: Printed circuit board (PCB) defect detection is challenging because many defects are tiny, low-contrast, and embedded in dense circuit backgrounds.
- **Key Idea**: A two-phase PCB defect detection framework combining structure-guided mixed masked pretraining with spatial continuity regularization.
- **Results**: 85.5% mAP0.5 and 52.3% mAP0.5:0.95, outperforming several strong baseline detectors.
- **Limitation**: Not explicitly stated

## 3D Avatar Outfit Transfer (1 papers)

### AvatarMix: Identity-Preserving Cross-Avatar Composition for Outfit Personalization
- **Problem**: Existing 3D avatar outfit transfer methods suffer from outfit or identity quality degradation when lifting 2D edits to 3D, or from intersection artifacts when separately modeling body and clothing layers.
- **Key Idea**: A compositional paradigm that directly composes the head and body from two high-fidelity Gaussian avatars, bypassing outfit quality degradation and intersection issues.
- **Results**: State-of-the-art results in outfit fidelity and identity preservation.
- **Limitation**: Not explicitly stated

## 3DGS Poisoning Detection (1 papers)

### Characterizing Detectability in 3DGS Poisoning: A Stage-wise Benchmark
- **Problem**: Defense and detection of poisoning attacks in 3D Gaussian Splatting (3DGS) remain underexplored; existing studies focus mainly on attack success, and the multi-stage nature of the 3DGS pipeline makes detection stage-dependent.
- **Key Idea**: Introduces a stage-wise view of detectability for poisoning in 3DGS, and proposes a benchmark (Poison-3DGS) to characterize stage-specific forensic signals across the reconstruction pipeline.
- **Results**: Detectability varies significantly across stages; no single stage dominates across attack types; different attacks exhibit distinct stage-specific forensic signals; later-stage signals (training dynamics, Gaussian parameter statistics) provide strong cues not observable earlier.
- **Limitation**: Not explicitly stated

## Shortcut Learning Analysis (1 papers)

### Low-Frequency Shortcuts in Texture-Driven Visual Learning
- **Problem**: Neural networks suffer from shortcut learning, which is well-studied in shape-driven benchmarks but not in texture-driven domains. This paper analyzes shortcut learning in texture-driven domains.
- **Key Idea**: Texture-driven domains suffer from low-frequency shortcuts, where models rely on a few low-frequency components (LFCs) with skewed spectral behavior, despite classification information being in higher-frequency fine-grained details.
- **Results**: Pruning LFCs improves ID accuracy by up to 8%, improves robustness to low-frequency corruptions by up to 40%, and introduces a trade-off for high-frequency corruptions. OOD accuracy depends on interaction between balanced spectral behavior and increased dependence on high-frequency features. Low-frequency shortcuts cause up to 70% accuracy drop under OOD corruptions.
- **Limitation**: Not explicitly stated

## Action Recognition with Sparse Trajectories (1 papers)

### TrAction: Action Recognition with Sparse Trajectories
- **Problem**: Modern action recognition models rely on dense RGB video volumes, which are memory- and compute-intensive and often exploit appearance and background shortcuts (e.g., predicting actions from objects or scenes instead of characteristic motion).
- **Key Idea**: Using sparse point trajectories as an efficient alternative input modality that is largely free of appearance and background biases, combined with a transformer architecture and masked-trajectory pretraining.
- **Results**: 45% top-1 on Something-Something V2 and 54% on EPIC-Kitchens-100; surpasses V-JEPA on time-reversal sensitivity; fusing with DINOv2 and V-JEPA 2 improves top-1 on Something-Something V2 by 8.7 and 1.6 points, respectively.
- **Limitation**: Not explicitly stated

## 4D Gaussian Splatting with Physics Simulation (1 papers)

### PersistGS: Differentiable Physics for Object Permanence in 4D Gaussian Splatting
- **Problem**: Dynamic 3D Gaussian Splatting methods fail when moving objects become fully occluded from all training cameras, as the Gaussians representing them receive no gradient signal and degrade.
- **Key Idea**: Restoring object permanence during occlusion by coupling differentiable rigid body simulation with 3D Gaussian Splatting, using predicted SE(3) trajectories that satisfy rigid body dynamics.
- **Results**: Outperforms constant velocity extrapolation by +2.46dB PSNR and comes within 0.19dB of a ground-truth trajectory upper bound.
- **Limitation**: Not explicitly stated

## Mixed-Modality Image Retrieval (1 papers)

### Mixed-Modality Dual Face-Hair Retrieval
- **Problem**: Existing image retrieval tasks do not support mixed-modality dual-reference queries where a face image specifies identity and a hairstyle reference can be either an image or text, requiring cross-component reasoning between two semantically independent attributes.
- **Key Idea**: Introduces the Dual Face-Hair Retrieval (DFHR) task and a unified framework (MFHC) that fuses disentangled identity and hairstyle embeddings through token injection and multi-view supervision.
- **Results**: Not explicitly stated
- **Limitation**: Not explicitly stated

## 3D Perception and Safety Reasoning for Mining (1 papers)

### From 3D Perception to Safety Reasoning: A Graph-Based Framework for Real-Time Underground Mine Monitoring
- **Problem**: Underground coal mining requires personnel and heavy equipment to operate within shared, confined, and poorly illuminated spaces where hazards such as equipment proximity violations, structural instabilities, and occluded blind spots are difficult to anticipate. Conventional monitoring systems can detect predefined events but lack the 3D scene understanding and contextual memory needed to identify complex or evolving hazards.
- **Key Idea**: A continuous monitoring framework that converts colourised 3D point clouds into structured and traceable safety reasoning outputs, combining 3D semantic perception, uncertainty-based anomaly detection, rule-based hazard checks, on-device LLM reasoning, and GraphRAG-based memory analysis.
- **Results**: The perception model achieved 92.7% accuracy at 30 FPS with low memory usage. Across 115 hazard scenarios, rule-based checks achieved 57% coverage, increasing to 76% with contextual LLM reasoning and 93% with memory-based reasoning using historical records. Qualitative results show uncertainty-derived anomaly signals support interpretation of out-of-distribution hazards.
- **Limitation**: Not explicitly stated

## Vision Foundation Model Integration (1 papers)

### PRISM: Synergizing Vision Foundation Models via Self-organized Expert Specialization
- **Problem**: Unifying the complementary strengths of diverse Vision Foundation Models (VFMs) into a single efficient model is challenged by negative transfer inherent in monolithic distillation.
- **Key Idea**: A dual-stream Mixture-of-Experts (MoE) framework that synergizes VFMs via modular specialization, using a two-stage paradigm of expertise deconstruction and dynamic recomposition.
- **Results**: PRISM establishes a new state of the art on PASCAL-Context and NYUD-v2, validating that sparse, emergent specialization is a scalable approach for integrating diverse visual knowledge.
- **Limitation**: Not explicitly stated

## Hand Avatar Generation (1 papers)

### PHAF-Personalized Hand Avatars in a Flash
- **Problem**: Slow optimization-based techniques for generating personalized photo-realistic hand avatars, which are not suitable for real-time deployment on edge devices.
- **Key Idea**: A personalized photo-realistic hand avatar that generates high-quality multi-view renders from just two images (dorsal and palmar views) with fast texture generation for real-time deployment.
- **Results**: Comparable to existing methods in visual fidelity while drastically reducing texture generation time by 30 times, enabling practical AR/VR applications.
- **Limitation**: Not explicitly stated

## Multimodal Fake News Detection (1 papers)

### IDO: Incongruity-aware Distribution Optimization for Multimodal Fake News Detection
- **Problem**: Existing multimodal fake news detection methods fail to explicitly model the semantic incongruity that characterizes deceptive multimodal content.
- **Key Idea**: Propose Incongruity-aware Distribution Optimization (IDO) to improve fake news detection by modeling factual incongruity and modality incongruity.
- **Results**: IDO achieves state-of-the-art performance.
- **Limitation**: Not explicitly stated

## Interpretable Medical Image Analysis (1 papers)

### A unified multi-task framework enables interpretable chest radiograph analysis
- **Problem**: Existing black-box multimodal deep learning systems for medical imaging are often confined to isolated tasks and overlook the trust-sensitive nature of clinical diagnosis as a multi-task process.
- **Key Idea**: Proposes IMT-CXR, an interpretable multi-task transformer that emulates radiologists' diagnostic workflow through three evidence-driven stages: disease recognition, attribute characterization, and evidence-integrated report generation with traceable decision pathways.
- **Results**: Competitive performance on ten CXR benchmarks; in a blinded evaluation of 160 historical reports, three radiologists rated 66% of AI-generated reports as comparable to or surpassing original clinical reports in diagnostic clarity.
- **Limitation**: Not explicitly stated

## Vision-Language Benchmark for Engineering Diagrams (1 papers)

### Enginuity: A Dataset and Benchmark for Vision-Language Understanding of Engineering Diagrams
- **Problem**: There is no public benchmark for measuring VLM capabilities on engineering diagrams, which differ from natural images or general documents due to dense spatial layouts, domain-specific symbols, and cross-references between visual callouts and structured parts tables.
- **Key Idea**: Introducing Enginuity, the first open dataset and benchmark for evaluating VLMs on complex engineering diagrams, with two tasks: structured parts-table extraction and free-form visual diagram question answering.
- **Results**: On Task 1, models reach Recall@all of 0.61-0.87 but Token F1pen of only 0.03-0.18; Task 2 reveals a consistent factual-reasoning gap across all models; token-overlap metrics under-report model capability by 2-6x relative to semantic similarity.
- **Limitation**: Not explicitly stated

## Feature Matching with Co-Visibility Modeling (1 papers)

### SAMatcher: Co-Visibility Modeling with Segment Anything for Robust Feature Matching
- **Problem**: Reliable correspondence estimation in image processing, particularly under large viewpoint and scale variations, where existing learning-based methods lack explicit modeling of jointly visible regions across views.
- **Key Idea**: Formulating correspondence estimation through co-visibility modeling by first predicting co-visible region masks and bounding boxes as structured priors, using the Segment Anything Model (SAM) with symmetric cross-view interaction.
- **Results**: Substantial improvements over existing matching pipelines, particularly under large viewpoint and scale variations.
- **Limitation**: Not explicitly stated

## Audio-Driven Portrait Animation (1 papers)

### Mamba-Enhanced Implicit Motion Learning for Audio-Driven Portrait Animation
- **Problem**: Synthesizing realistic and temporally coherent human animations from a single static image and audio, moving beyond conventional keypoint-based methods that struggle to capture subtle motion dynamics.
- **Key Idea**: A novel implicit-motion framework with a two-stage pipeline that decouples motion prediction from rendering, using a Mamba-enhanced diffusion model for unsupervised learning of fine-grained motion patterns.
- **Results**: Outperforms prior work across multiple public benchmarks and collected data in accuracy, naturalness, and temporal coherence, setting a new state-of-the-art.
- **Limitation**: Not explicitly stated

## Scientific Image Evaluation (1 papers)

### Towards Characterizing Scientific Image Utility and Upgradability
- **Problem**: Scientific images face integrity threats from AI-generated content that introduces subtle errors, and existing evaluation paradigms (perceptual quality metrics and language models) are inadequate for assessing scientific validity.
- **Key Idea**: Proposes the SIU^2A framework introducing two complementary dimensions for scientific image evaluation: Utility (error detection and correction feasibility) and Upgradability (quality of correction).
- **Results**: Experiments reveal that current multimodal systems exhibit significant limitations in both scientific error assessment and faithful correction, exposing a fundamental gap between visual perception and scientific usability.
- **Limitation**: Not explicitly stated

## ✨ Insight of the Week

Most new papers focus on accelerating inference speed. However, none compare to the same baseline. Consider running a unified benchmark next week.
