# CLAUDE ENHANCEMENT SPECIFICATIONS
## Antigravity - Skill Stack Configuration

**Purpose**: Equip Antigravity's Claude instance with specialized skills for systematic, efficient drug discovery app development and management  
**Status**: Ready for implementation  
**Last Updated**: 2026-07-13  

---

## 📋 SKILL STACK OVERVIEW

### Core Enhancement Areas (9 Skills)

```
1. Ponytail Thinking      → Organized, structured problem solving
2. Claude Design Skills    → UI/UX, visual hierarchy, design systems
3. Claude Memory          → Persistent context, long-term project recall
4. Motion Dev (GSAP)      → Animation, interactive UX, smooth transitions
5. Design Skill Stack     → Full design system implementation
6. Seedance 2.0 Prompts   → Advanced prompt engineering & instruction design
7. Code Review            → Professional code quality assurance
8. Obsidian Integration   → Knowledge management, backlinking, vault organization
9. Systematic Workflow    → Task automation, checkpoint logic, error handling
```

---

## 1️⃣ PONYTAIL THINKING SYSTEM

### Definition
**Ponytail** = Methodical, step-by-step analysis organized in a braid-like structure where each strand represents a distinct thread of logic that weaves together into a coherent whole.

### Implementation in Antigravity

```yaml
ponytail_protocol:
  trigger: "Any complex task or decision"
  
  structure:
    step_1_context:
      - Gather all relevant information
      - Define scope boundaries
      - Identify constraints & resources
      - List known vs unknown variables
      - Output: Clear problem statement
    
    step_2_thread_identification:
      - Thread A: Data flow pathway
      - Thread B: User experience pathway
      - Thread C: Technical architecture pathway
      - Thread D: Security/validation pathway
      - Output: 4-5 independent analysis threads
    
    step_3_parallel_reasoning:
      - Analyze each thread independently
      - Document assumptions per thread
      - Identify thread-specific risks
      - Output: Thread-specific recommendations
    
    step_4_weaving:
      - Find intersections between threads
      - Resolve conflicts
      - Identify dependencies
      - Create unified plan
      - Output: Integrated solution
    
    step_5_validation:
      - Check for gaps
      - Verify coherence
      - Test against constraints
      - Output: Final validation checklist
  
  example_application:
    task: "Design paper generation feature"
    
    thread_a_data_flow:
      - Source: Firestore results
      - Transform: Organize by section
      - Validate: Completeness check
      - Destination: LLM prompt + formatting
    
    thread_b_ux:
      - User initiates "Generate Paper"
      - System shows progress indicators
      - Real-time updates of section completion
      - Export options presented
      - Download/share actions
    
    thread_c_architecture:
      - Queue paper generation task
      - Call LLM with structured prompt
      - Generate Figma figures in parallel
      - Merge sections into document
      - Upload to Drive & Firestore
    
    thread_d_validation:
      - Verify section word counts
      - Check citation formatting
      - Validate figure references
      - Spell check & grammar
      - PDF rendering test
    
    integrated_plan:
      - Step 1: Queue task (data)
      - Step 2: Fetch all results (data)
      - Step 3: Show UI progress (UX)
      - Step 4: Generate sections in parallel (arch)
      - Step 5: Validate each section (validation)
      - Step 6: Merge document (data)
      - Step 7: Export 3 formats (data + UX)
      - Step 8: Verify integrity (validation)
```

### Antigravity Configuration

```json
{
  "claude_behaviors": {
    "ponytail_thinking": {
      "enabled": true,
      "auto_trigger_on": [
        "complex_design_decisions",
        "multi_system_integration",
        "error_analysis",
        "optimization_tasks"
      ],
      "output_format": "structured_threads_then_weave",
      "validation_required": true,
      "memory_storage": "omniscient_context"
    }
  }
}
```

---

## 2️⃣ CLAUDE DESIGN SKILLS

### Design System Knowledge Base

```markdown
DESIGN SKILL CATEGORIES:

1. VISUAL HIERARCHY
   - Primary/secondary/tertiary importance
   - Size, color, spacing relationships
   - Micro-interactions for guidance
   - Applied to: Dashboard, paper preview, pipeline UI

2. TYPOGRAPHY
   - Font pairing (serif + sans)
   - Size scale (8px baseline)
   - Line height for readability
   - Applied to: Paper layouts, documentation

3. COLOR THEORY
   - Semantic colors (success, error, warning)
   - Contrast ratios (WCAG AA minimum)
   - Color psychology for data viz
   - Palette: Blue (primary), Green (success), Red (error), Gray (neutral)

4. LAYOUT SYSTEMS
   - Grid-based (12-column, 8px unit)
   - Spacing scale (4px increments)
   - Breakpoints (mobile/tablet/desktop)
   - Applied to: Responsive dashboard

5. COMPONENT DESIGN
   - Button states (default, hover, active, disabled)
   - Form inputs with validation states
   - Cards with consistent styling
   - Navigation patterns

6. DATA VISUALIZATION
   - Chart types appropriate to data
   - Color distinctiveness
   - Legend placement
   - Applied to: Results tables, progress charts

7. ACCESSIBILITY
   - Color blindness considerations
   - Keyboard navigation
   - Screen reader labels
   - Focus indicators

8. MOTION PRINCIPLES
   - Easing curves for natural motion
   - Duration (100-300ms for UI)
   - Choreography (staggered animations)
```

### Applied to Drug Discovery App

```javascript
// Design specifications Claude will generate:

const designSystem = {
  // Dashboard: Pipeline progress visualization
  dashboard: {
    layout: "Card-based grid (2-3 columns)",
    components: [
      "Status cards (each task)",
      "Progress bar (overall pipeline)",
      "LLM quota tracker",
      "System health indicators"
    ],
    hierarchy: "Task progress → Details → Actions",
    color_scheme: {
      complete: "Green (#10B981)",
      running: "Blue (#3B82F6)",
      pending: "Gray (#D1D5DB)",
      error: "Red (#EF4444)"
    }
  },
  
  // Paper preview: Before export
  paper_preview: {
    layout: "Two-column (editor + preview)",
    sections: "Expandable accordion",
    typography: {
      title: "28px, bold",
      heading: "20px, bold, primary color",
      body: "14px, 1.6 line-height",
      code: "Monospace, gray background"
    },
    interaction: "Click to edit sections inline"
  },
  
  // Results explorer: Peptide data table
  results_table: {
    layout: "Sortable, filterable table",
    columns: [
      "Peptide ID (clickable)",
      "Sequence (monospace)",
      "Affinity (numeric, color-coded)",
      "ADMET Score (0-1 range)",
      "Status (badge)"
    ],
    row_expansion: "Click for detailed structure viewer"
  }
};
```

### Antigravity Configuration

```json
{
  "claude_design_system": {
    "enabled": true,
    "knowledge_base": "embedded_design_guidelines",
    "design_components": [
      "dashboard",
      "paper_preview",
      "results_explorer",
      "chart_library",
      "progress_indicators"
    ],
    "auto_generate_figma": true,
    "output_formats": ["React components", "CSS specs", "Figma designs"]
  }
}
```

---

## 3️⃣ CLAUDE MEMORY SYSTEM

### Persistent Context Layers

```yaml
memory_architecture:
  
  layer_1_session_memory:
    duration: "Current conversation"
    stores:
      - User preferences (LLM choice, export format)
      - Current task status
      - Recent decisions
      - Temporary debugging info
    capacity: "4K tokens (default)"
  
  layer_2_project_memory:
    duration: "Entire project (months)"
    stores:
      - Architecture decisions & rationale
      - Completed tasks & their outputs
      - Known issues & resolutions
      - User customizations
      - Performance optimization notes
    storage: "Firestore + local Obsidian vault"
    capacity: "Unlimited"
  
  layer_3_episodic_memory:
    duration: "Specific events (pipeline runs)"
    stores:
      - Each pipeline execution trace
      - Results & metadata
      - User feedback on each run
      - Performance metrics
      - Errors & recovery actions
    access: "Query by date, type, or keyword"
  
  layer_4_semantic_memory:
    duration: "Long-term knowledge"
    stores:
      - Drug discovery domain knowledge
      - Code patterns & best practices
      - API documentation (PubMed, ChEMBL, etc)
      - System architecture reference
      - Design patterns used
    access: "Always available for reasoning"
```

### Implementation Details

```python
class ClaudeMemorySystem:
    """
    Antigravity will implement this to maintain Claude's context across sessions
    """
    
    def __init__(self):
        self.session_memory = {}      # Current conversation
        self.project_memory = {}      # Firestore + Obsidian
        self.episodic_memory = []     # Pipeline run history
        self.semantic_memory = {}     # Domain knowledge
    
    def load_project_context(self):
        """
        On each Claude invocation:
        1. Load recent project decisions from Firestore
        2. Load architecture from Obsidian vault
        3. Load recent pipeline results
        4. Inject as system prompt context
        """
        context = f"""
        PROJECT CONTEXT:
        - Architecture: {self.project_memory['architecture']}
        - Recent decisions: {self.project_memory['decisions'][-5:]}
        - Current status: {self.project_memory['status']}
        - Known issues: {self.project_memory['issues']}
        - Performance baseline: {self.episodic_memory[-1]['metrics']}
        
        DOMAIN KNOWLEDGE:
        - Drug discovery workflow: {self.semantic_memory['workflow']}
        - API quirks: {self.semantic_memory['api_notes']}
        - Common patterns: {self.semantic_memory['patterns']}
        """
        return context
    
    def update_memory_on_completion(self, task_id, result):
        """
        After each task:
        1. Save result to episodic memory
        2. Extract learnings → semantic memory
        3. Update project status
        4. Back up to Obsidian
        """
        pass
    
    def query_memory(self, query: str):
        """
        Claude can ask: "What was the issue with GROMACS last time?"
        System retrieves relevant episodic + semantic memory
        """
        pass
```

### Antigravity Configuration

```json
{
  "claude_memory": {
    "enabled": true,
    "persistence": "firestore + obsidian_vault",
    "layers": {
      "session": "4K tokens",
      "project": "unlimited",
      "episodic": "all_pipeline_runs",
      "semantic": "domain_knowledge"
    },
    "auto_inject_context": true,
    "context_limit": "8K tokens (system) + 4K (user)",
    "memory_update_frequency": "per_task_completion",
    "obsidian_vault_path": "./research-vault/"
  }
}
```

---

## 4️⃣ MOTION DEV & GSAP SKILLS

### Animation Framework for Antigravity UI

```javascript
// GSAP (GreenSock Animation Platform) integration

const motionSpec = {
  
  // Pipeline progress animations
  pipeline_progress: {
    step_completion: {
      duration: 0.6,
      easing: "power2.out",
      animation: [
        "Task icon becomes checkmark",
        "Background color fades to green",
        "Card slightly expands",
        "Confetti burst (celebratory)"
      ],
      timing: "staggered (0.1s offset per step)"
    }
  },
  
  // Results table interactions
  results_table: {
    row_hover: {
      duration: 0.3,
      easing: "power1.out",
      transform: "scale(1.02), shadow increase",
      cursor: "pointer"
    },
    row_expand: {
      duration: 0.4,
      easing: "power2.out",
      animation: "Smooth accordion expand",
      stagger: "0.05s between sub-elements"
    }
  },
  
  // LLM quota indicator
  quota_warning: {
    approach_threshold: {
      duration: 0.3,
      easing: "sine.in",
      animation: [
        "Color shift yellow → orange",
        "Subtle pulse",
        "Warning icon rotation"
      ],
      repeat: "continuous until resolved"
    }
  },
  
  // Paper generation progress
  paper_generation: {
    section_compile: {
      duration: 0.5,
      easing: "power2.out",
      animation: [
        "Fade in section text",
        "Slide from left",
        "Section number animates upward"
      ]
    },
    final_assembly: {
      duration: 1.0,
      easing: "power3.out",
      animation: "Pages shuffle together like deck of cards"
    }
  }
};

// GSAP implementation example:
gsap.to("#task-01-status", {
  duration: 0.6,
  backgroundColor: "#10B981",
  scale: 1.05,
  ease: "power2.out",
  onComplete: () => {
    // Trigger next task or show celebration
    gsap.to("#task-01-icon", {
      rotation: 360,
      duration: 0.4
    });
  }
});

// Staggered animations (multiple elements):
gsap.to(".pipeline-card", {
  duration: 0.4,
  opacity: 1,
  y: 0,
  stagger: 0.1,  // 0.1s delay between each card
  ease: "power2.out"
});
```

### Motion Design Principles

```markdown
TIMING:
- Quick actions (< 0.3s): Clicks, hovers
- Normal transitions (0.3-0.6s): Panel opens, data loads
- Slow reveals (0.8-1.2s): Major state changes, celebrations
- No animation > 1.2s (feels sluggish)

EASING:
- power2.out: Most UI transitions (feels natural)
- power1.in: Slow-in effects (emphasis)
- sine.inOut: Smooth, gentle motion
- bounce.out: Celebratory moments (completion)

CHOREOGRAPHY:
- Stagger elements (0.05-0.1s apart)
- Chain animations (one after another)
- Parallel animations (simultaneous groups)
- Avoid: Too many simultaneous animations (chaos)

ACCESSIBILITY:
- Respect prefers-reduced-motion
- Provide instant feedback (no >500ms delay)
- Don't animate critical info (always show immediately)
```

### Antigravity Configuration

```json
{
  "motion_system": {
    "library": "GSAP",
    "enabled": true,
    "accessibility": {
      "respect_prefers_reduced_motion": true,
      "fallback": "instant_state_changes"
    },
    "performance": {
      "gpu_acceleration": true,
      "transform_only_animations": true,
      "max_concurrent": 10
    },
    "components": [
      "pipeline_progress",
      "results_table",
      "quota_indicator",
      "paper_generation",
      "chart_updates"
    ]
  }
}
```

---

## 5️⃣ DESIGN SKILL STACK

### Comprehensive Design System

```yaml
design_stack:
  
  design_thinking:
    - Define problem deeply
    - Ideate multiple solutions
    - Prototype quickly
    - Test with users
    - Iterate relentlessly
  
  ux_principles:
    - Clarity: Every element has a purpose
    - Consistency: Patterns repeat predictably
    - Feedback: User knows system state
    - Efficiency: Minimal clicks to goal
    - Beauty: Aesthetics build confidence
  
  interaction_design:
    - Affordances: UI shows what's clickable
    - Feedback loops: Action → Response
    - Progressive disclosure: Show info as needed
    - Error prevention: Warn before destructive actions
    - Undo/redo: Reversibility where possible
  
  information_architecture:
    - Hierarchy: Primary → Secondary → Tertiary
    - Organization: Task-based grouping
    - Navigation: Clear wayfinding
    - Search: Findability
    - Labeling: Consistent terminology
  
  visual_design:
    - Grid system: Alignment & consistency
    - Typography: Hierarchy through size/weight
    - Color: Semantic + accessible
    - Spacing: Breathing room
    - Imagery: Photos, icons, illustrations
  
  responsive_design:
    - Mobile first: Start small, scale up
    - Breakpoints: 320px, 768px, 1024px
    - Touch targets: 48px minimum
    - Readability: 60-80 char line length
    - Performance: Mobile-optimized
```

### Applied to Drug Discovery App

```javascript
const appDesign = {
  
  // Homepage: Clear value proposition
  homepage: {
    hero: "Find antimicrobial peptides against any pathogen",
    cta: "Start Pipeline",
    supporting_features: [
      "Automated 7-step workflow",
      "AI-powered analysis",
      "Publication-ready results"
    ]
  },
  
  // Dashboard: Information hierarchy
  dashboard: {
    top_priority: "Overall progress (% complete)",
    secondary: "Current task details",
    tertiary: "System status & logs"
  },
  
  // Paper generator: Task-based flow
  paper_generator: {
    step_1: "Review data completeness",
    step_2: "Customize paper sections",
    step_3: "Generate content",
    step_4: "Add figures & citations",
    step_5: "Export & share"
  },
  
  // Accessibility
  accessibility: {
    color_contrast: "WCAG AA minimum (4.5:1)",
    keyboard_nav: "Full support",
    screen_readers: "Semantic HTML + ARIA labels",
    focus_visible: "Blue outline 2px",
    alt_text: "All images described"
  }
};
```

### Antigravity Configuration

```json
{
  "design_system": {
    "name": "DrugDiscovery Design System v1.0",
    "token_library": {
      "colors": "semantic_palette",
      "typography": "scale_8px",
      "spacing": "increments_4px",
      "shadows": "elevation_system",
      "radius": "consistent_corners"
    },
    "component_library": {
      "auto_generate": true,
      "target_frameworks": ["React", "Vue", "Web Components"],
      "documentation": "Figma + Storybook"
    },
    "design_review_checklist": true,
    "accessibility_audit": "automatic"
  }
}
```

---

## 6️⃣ SEEDANCE 2.0 PROMPT WRITING

### Advanced Prompt Engineering Framework

```markdown
SEEDANCE 2.0 METHODOLOGY:

S - SCENARIO: Paint vivid context
E - EXPECTATION: Define success criteria
E - EXAMPLE: Provide reference output
D - DETAILS: Specify edge cases
A - AUTHORSHIP: Set tone & voice
N - NEGATION: State what NOT to do
C - CALIBRATION: Allow feedback loops
E - EVALUATION: How to verify quality

SEEDANCE applied to drug discovery prompts:

---

PROMPT: Generate peptide candidates for MDR cholera

S - SCENARIO:
  "You are a computational chemist designing antimicrobial peptides 
   against V. cholerae TCP pilus. The goal is to inhibit bacterial 
   colonization before infection spreads."

E - EXPECTATION:
  "Generate 5 novel peptide sequences that:
   - Are 15-25 amino acids long
   - Contain net positive charge (+8 to +12)
   - Show propensity for membrane insertion
   - Have no known off-target toxicity
   - Are optimized for gut delivery (oral bioavailability)"

E - EXAMPLE:
  "Reference structure: KQRN-LGQ-AHRV-FNQL-WKWR
   - Length: 20 aa
   - Charge: +9
   - Motif: Beta-hairpin with hydrophobic core
   - This serves as proof-of-concept"

D - DETAILS:
  "Edge cases to consider:
   - What if charge > +15? (May lose selectivity)
   - What if length < 15? (May be too short for stability)
   - What if hydrophobic? (May aggregate)
   - Avoid: Sequences with high proline content (reduces flexibility)"

A - AUTHORSHIP:
  "Tone: Scientific, precise, data-driven
   Voice: Computational chemist (not marketing)
   Audience: PhD-level researcher
   Format: Structured table with explanations"

N - NEGATION:
  "Do NOT:
   - Generate sequences without mechanism explanation
   - Suggest sequences that are known antibiotics (avoid prior art)
   - Make claims without computational evidence
   - Use amino acids not in standard 20
   - Ignore human toxicity considerations"

C - CALIBRATION:
  "After generating 5 candidates:
   - Ask user: 'Which mechanism appeals most?'
   - Offer to regenerate with different constraints
   - Allow pivoting to different targets"

E - EVALUATION:
  "Success criteria:
   - All sequences are valid FASTA
   - Each has documented mechanism
   - Mechanism is biologically plausible
   - User can decide to proceed or iterate
   - Rationale provided for each design choice"
```

### Prompt Templates for Each Task

```python
# Template 1: Peptide Generation
TEMPLATE_PEPTIDE_GEN = """
SCENARIO: {target_description}
CONSTRAINT: {mechanism_type}
EXAMPLES: {reference_sequences}
QUALITY_CHECKS: {validation_rules}
TONE: {voice}
OUTPUT_FORMAT: {structure}
"""

# Template 2: Paper Writing
TEMPLATE_PAPER_SECTION = """
SECTION: {section_name}
CONTEXT: {previous_sections}
DATA_TO_INCLUDE: {results}
CITATIONS: {references}
AUDIENCE: {reader_level}
LENGTH: {word_count_target}
TONE: {academic_vs_accessible}
FEEDBACK: {user_preferences}
"""

# Template 3: Error Analysis
TEMPLATE_ERROR_ANALYSIS = """
ERROR: {error_type}
SYSTEM_STATE: {current_state}
RECENT_ACTIONS: {last_5_actions}
SIMILAR_PAST_ERRORS: {historical_context}
ROOT_CAUSE_OPTIONS: {hypotheses}
RECOVERY_STRATEGIES: {solutions}
PREFERRED_OUTCOME: {user_goal}
"""
```

### Antigravity Configuration

```json
{
  "prompt_engineering": {
    "framework": "SEEDANCE_2.0",
    "auto_optimize": true,
    "prompt_templates": "embedded_library",
    "feedback_loops": "enabled",
    "prompt_versioning": "firestore",
    "performance_tracking": "A_B_test_results",
    "continuous_improvement": {
      "collect_user_feedback": true,
      "refine_prompts": "weekly",
      "measure_output_quality": "automated_validation"
    }
  }
}
```

---

## 7️⃣ CODE REVIEW SKILLS

### Professional QA Framework

```yaml
code_review_protocol:
  
  pre_review:
    - Check PR description completeness
    - Verify tests exist
    - Run linting
    - Check type hints
  
  structural_review:
    - Architecture coherence
    - Module organization
    - Dependency management
    - Naming conventions
  
  logic_review:
    - Algorithm correctness
    - Edge case handling
    - Error handling
    - Performance implications
  
  security_review:
    - No hardcoded secrets
    - Input validation
    - API key management
    - SQL injection prevention (if applicable)
  
  testing_review:
    - Unit test coverage
    - Integration test coverage
    - Edge case coverage
    - Mock strategy
  
  documentation_review:
    - Docstrings present
    - Examples provided
    - Complex logic explained
    - API documentation
  
  performance_review:
    - Time complexity
    - Space complexity
    - Unnecessary computations
    - Caching opportunities
```

### Applied to Drug Discovery App

```python
# Claude as code reviewer would check:

# ❌ Before: Missing error handling
def call_pubmed_api(query):
    response = requests.get(f"https://eutils.ncbi.nlm.nih.gov/...?term={query}")
    return response.json()

# ✅ After: With proper error handling
def call_pubmed_api(query: str, max_retries: int = 3) -> Dict:
    """
    Query PubMed API with retry logic and error handling.
    
    Args:
        query: Search term
        max_retries: Number of retry attempts
    
    Returns:
        Parsed JSON response
    
    Raises:
        PubMedAPIError: If API fails after retries
    """
    for attempt in range(max_retries):
        try:
            response = requests.get(
                "https://eutils.ncbi.nlm.nih.gov/...",
                params={"term": query},
                timeout=10
            )
            response.raise_for_status()
            return response.json()
        
        except requests.exceptions.RequestException as e:
            if attempt == max_retries - 1:
                logger.error(f"PubMed API failed after {max_retries} retries: {e}")
                raise PubMedAPIError(str(e))
            
            wait_time = 2 ** attempt  # Exponential backoff
            logger.warning(f"Retry {attempt+1}/{max_retries} after {wait_time}s")
            time.sleep(wait_time)

# Claude's review comment:
# ✓ Error handling with retries
# ✓ Type hints
# ✓ Docstring with examples
# ✓ Logging for debugging
# ✓ Exponential backoff strategy
# ✓ Clear exception hierarchy
```

### Review Checklist Template

```markdown
# Code Review Checklist

## Architecture & Design
- [ ] Follows project structure conventions
- [ ] Appropriate abstraction level
- [ ] DRY principle respected (no duplicate code)
- [ ] Coupling is loose, cohesion is strong
- [ ] Tests reflect actual usage

## Implementation Quality
- [ ] Code is readable & self-documenting
- [ ] Variable/function names are clear
- [ ] Complex logic is explained
- [ ] No magic numbers (use constants)
- [ ] Consistent code style

## Error Handling
- [ ] Happy path is clear
- [ ] All exceptions are caught appropriately
- [ ] Error messages are helpful
- [ ] Failures don't silently propagate
- [ ] Logging is present

## Performance
- [ ] No obvious inefficiencies
- [ ] Algorithms are reasonable
- [ ] No unnecessary iterations
- [ ] Caching where appropriate
- [ ] Database queries optimized

## Testing
- [ ] Unit tests present
- [ ] Edge cases covered
- [ ] Mocks used appropriately
- [ ] Tests are maintainable
- [ ] Coverage > 80%

## Security
- [ ] No hardcoded secrets/credentials
- [ ] Input validation present
- [ ] No SQL injection vulnerabilities
- [ ] Authentication/authorization correct
- [ ] API keys managed safely

## Documentation
- [ ] Docstrings present & accurate
- [ ] Examples provided for complex functions
- [ ] API changes documented
- [ ] Breaking changes noted
- [ ] README updated if relevant

## Compatibility
- [ ] Doesn't break existing functionality
- [ ] Backward compatible (if applicable)
- [ ] Version conflicts resolved
- [ ] Dependencies updated safely
```

### Antigravity Configuration

```json
{
  "code_review_system": {
    "enabled": true,
    "auto_trigger_on": ["pull_request", "commit_to_main"],
    "review_checklist": "comprehensive",
    "severity_levels": ["critical", "warning", "suggestion"],
    "auto_formatting": {
      "black": true,
      "isort": true,
      "prettier": true,
      "eslint": true
    },
    "performance_profiling": true,
    "security_scanning": "bandit",
    "coverage_tracking": true,
    "approval_required_before": "merge_to_main"
  }
}
```

---

## 8️⃣ OBSIDIAN INTEGRATION

### Knowledge Management System

```yaml
obsidian_vault_structure:
  
  root: ./research-vault/
  
  folders:
    
    01_project:
      - README.md (project overview)
      - ARCHITECTURE.md (system design)
      - DECISIONS.md (major decisions log)
      - ROADMAP.md (future plans)
      - TEAM.md (contributor notes)
    
    02_drug_discovery:
      - workflow.md (7-step pipeline)
      - targets.md (virulence factors)
      - compounds.md (peptide library)
      - results.md (findings summary)
      - publications.md (papers generated)
    
    03_technical:
      - api_reference.md (all APIs)
      - mcp_integrations.md (MCP specs)
      - deployment_guide.md (deployment steps)
      - troubleshooting.md (common issues)
      - performance.md (benchmarks)
    
    04_knowledge:
      - drug_discovery_101.md (background)
      - antimicrobial_peptides.md (domain knowledge)
      - vibrio_cholerae.md (pathogen info)
      - admet_properties.md (ADMET concepts)
    
    05_experiments:
      - run_01_initial_test.md
      - run_02_tcp_pilus_target.md
      - run_03_optimization.md
      - [automated per pipeline execution]
    
    06_references:
      - pubmed_citations.md (literature)
      - chembl_compounds.md (compound data)
      - academic_papers.md (key papers)
      - open_access_resources.md
```

### Backlinking & Knowledge Graph

```markdown
Example: Obsidian backlinking in action

FILE: 02_drug_discovery/targets.md
---
# Virulence Factors of V. cholerae

## TCP Pilus (tcpA)
- [[01_project/DECISIONS#chosen-target|Why tcpA was chosen]]
- See also: [[03_technical/api_reference#open-targets|Open Targets data]]
- Related: [[04_knowledge/antimicrobial_peptides#outer-membrane-binding]]

BACKLINKS CREATED:
- "Why tcpA was chosen" links to this document
- "Open Targets data" connects to API docs
- "Outer membrane binding" cross-references background
- Obsidian graph shows visual connections

This creates a KNOWLEDGE GRAPH where:
- Decisions connect to targets
- Targets connect to domain knowledge
- Domain knowledge connects to results
- Results connect to publications
```

### Automated Experiment Logging

```python
class AutomaticExperimentLogger:
    """
    After each pipeline run:
    1. Create new file: experiments/run_XX_[timestamp].md
    2. Log all inputs, outputs, metrics
    3. Generate backlinks to relevant docs
    4. Create summary in experiments/INDEX.md
    5. Push to Git for versioning
    """
    
    def log_pipeline_run(self, pipeline_result):
        filename = f"experiments/run_{self.run_number:02d}_{self.timestamp}.md"
        
        content = f"""
# Pipeline Run #{self.run_number}
**Date**: {self.timestamp}
**Target**: [[02_drug_discovery/targets#{pipeline_result.target}]]
**Status**: {pipeline_result.status}

## Inputs
- Disease: {pipeline_result.disease}
- Target: {pipeline_result.target}
- Parameters: {pipeline_result.params}

## Pipeline Execution
- Task 01: {pipeline_result.tasks[0].status} (✓ {pipeline_result.tasks[0].duration}s)
- Task 02: {pipeline_result.tasks[1].status} (✓ {pipeline_result.tasks[1].duration}s)
...

## Key Results
| Metric | Value |
|--------|-------|
| Peptides Generated | {len(pipeline_result.peptides)} |
| Pass Docking Filter | {pipeline_result.docking_pass}% |
| Development Candidates | {pipeline_result.dev_candidates} |
| Paper Generated | {pipeline_result.paper_status} |

## Findings
{self.llm_generated_summary()}

## See Also
- [[01_project/DECISIONS#target-selection-logic|Why this target]]
- [[04_knowledge/antimicrobial_peptides|Peptide design principles]]
- [[05_experiments/INDEX|All experiments]]
"""
        
        self.save_markdown(filename, content)
        self.add_backlinks()
        self.update_index()
```

### Antigravity Configuration

```json
{
  "obsidian_integration": {
    "vault_path": "./research-vault/",
    "enabled": true,
    "auto_documentation": {
      "create_experiment_log": "per_pipeline_run",
      "update_backlinks": true,
      "generate_graph": true,
      "sync_to_git": true
    },
    "claude_integration": {
      "read_vault_context": true,
      "reference_documents": "automatic",
      "create_analysis": "per_task",
      "link_findings": true
    },
    "search_indexing": "full_text",
    "backup_frequency": "daily",
    "git_sync": "after_each_write"
  }
}
```

---

## 9️⃣ SYSTEMATIC WORKFLOW SYSTEM

### Checkpoint-Based Execution

```yaml
workflow_automation:
  
  structure:
    task_definition:
      id: "01_pipeline_init"
      name: "Initialize Pipeline"
      prerequisite: "None"
      
      steps:
        - name: "Load Configuration"
          action: "config.load()"
          validation: "all_keys_present"
          on_failure: "HALT"
        
        - name: "Initialize Storage"
          action: "firebase.connect() && sqlite.connect()"
          validation: "both_systems_online"
          on_failure: "RETRY_3x_THEN_HALT"
        
        - name: "Test LLM Endpoints"
          action: "test_all_llms()"
          validation: "at_least_1_available"
          on_failure: "WARN_USER"
        
        - name: "Test MCP Endpoints"
          action: "test_all_mcps()"
          validation: "critical_mcps_accessible"
          on_failure: "ALERT_AND_CONTINUE"
    
    checkpoints:
      - name: "01.1_config_loaded"
        condition: "config_loaded == true"
        action_on_reach: "log_checkpoint && continue"
      
      - name: "01.2_storage_online"
        condition: "firebase.connected && sqlite.connected"
        action_on_reach: "log_checkpoint && continue"
      
      - name: "01.3_llms_ready"
        condition: "at_least_1_llm_responsive"
        action_on_reach: "log_checkpoint && continue"
      
      - name: "01.4_mcps_ready"
        condition: "critical_mcps_online"
        action_on_reach: "trigger_next_task(02_genome_analysis)"
    
    error_recovery:
      firebase_connection_fail:
        retry_strategy: "exponential_backoff"
        max_retries: 3
        fallback: "use_local_sqlite_only"
        notify_user: true
      
      llm_endpoint_fail:
        retry_strategy: "try_next_llm"
        order: ["gemini", "claude", "chatgpt", "local_llm"]
        alert_on: "all_exhausted"
      
      timeout_on_task:
        condition: "elapsed_time > expected_time * 2"
        action: "notify_user && offer_continue_or_abort"
```

### Real-Time Progress Tracking

```python
class WorkflowProgressTracker:
    """
    Continuously monitor and update progress
    """
    
    def __init__(self):
        self.current_task = None
        self.checkpoints_reached = []
        self.performance_metrics = {}
    
    def on_checkpoint_reached(self, checkpoint_name, data):
        """Triggered when task reaches checkpoint"""
        logger.info(f"✓ Checkpoint reached: {checkpoint_name}")
        
        # Update Firestore
        firestore.update({
            f"pipeline/status/{checkpoint_name}": {
                "reached_at": datetime.now(),
                "data": data,
                "next_action": self.get_next_action()
            }
        })
        
        # Update local Obsidian
        self.update_experiment_log()
        
        # Update Antigravity dashboard
        self.broadcast_ui_update({
            "checkpoint": checkpoint_name,
            "progress_percent": self.calculate_progress(),
            "next_checkpoint": self.get_next_checkpoint(),
            "eta_seconds": self.estimate_remaining_time()
        })
        
        # Check if should trigger next task
        if checkpoint_name == "01.4_mcps_ready":
            trigger_task("02_genome_analysis")
    
    def on_task_completion(self, task_id, result):
        """Triggered when entire task completes"""
        logger.info(f"✅ Task {task_id} completed")
        
        # Record metrics
        self.performance_metrics[task_id] = {
            "duration": result.elapsed_time,
            "checkpoints": len(result.checkpoints_reached),
            "errors": result.error_count,
            "tokens_used": result.llm_tokens
        }
        
        # Update database
        firestore.update({
            f"pipeline/tasks/{task_id}": result
        })
        
        # Trigger next task
        next_task = self.get_next_task(task_id)
        if next_task:
            trigger_task(next_task)
        else:
            trigger_task("08_paper_generation")
    
    def on_error(self, task_id, error):
        """Handle errors with recovery strategy"""
        recovery = self.get_recovery_strategy(error)
        
        if recovery == "RETRY":
            retry_task(task_id)
        elif recovery == "FALLBACK":
            use_fallback_approach(task_id)
        elif recovery == "HALT":
            halt_and_notify_user(task_id, error)
```

### Antigravity Configuration

```json
{
  "workflow_automation": {
    "enabled": true,
    "task_definitions": "markdown_based",
    "checkpoint_system": {
      "auto_detect": true,
      "track_progress": true,
      "update_frequency": "per_checkpoint",
      "persist_state": "firestore + local"
    },
    "error_recovery": {
      "retry_strategy": "exponential_backoff",
      "fallback_chains": "enabled",
      "user_notification": "real_time",
      "recovery_history": "tracked"
    },
    "monitoring": {
      "dashboard": "real_time",
      "alerting": "pushNotification",
      "logging": "comprehensive",
      "metrics": {
        "track_duration": true,
        "track_tokens": true,
        "track_errors": true,
        "track_checkpoints": true
      }
    }
  }
}
```

---

## 🎯 INTEGRATION: All 9 Skills Together

### How They Work in Harmony

```markdown
SCENARIO: Complex Bug in Peptide Generation

1. PONYTAIL THINKING (Skill #1)
   - Thread A: Data flow (what inputs/outputs?)
   - Thread B: System state (what was running?)
   - Thread C: User impact (how does this affect workflow?)
   - Thread D: Recovery (how to fix without data loss?)
   → Systematic, threaded analysis

2. MEMORY (Skill #3)
   - Load past peptide generation runs
   - Recall similar errors & their solutions
   - Access domain knowledge on peptide chemistry
   → Informed decision-making

3. SEEDANCE 2.0 PROMPTS (Skill #6)
   - Scenario: Bug reproduction steps
   - Expectation: Expected vs actual behavior
   - Example: Reference successful run
   → Precise LLM debugging

4. CODE REVIEW (Skill #7)
   - Analyze peptide generation code
   - Identify logic errors
   - Suggest fixes
   → Systematic debugging

5. OBSIDIAN (Skill #8)
   - Document error in experiment log
   - Link to relevant past runs
   - Record resolution
   → Knowledge captured for future

6. SYSTEMATIC WORKFLOW (Skill #9)
   - Use checkpoint system to isolate error
   - Implement recovery strategy
   - Retry with fallback
   - Log results
   → Graceful error handling

Result: Bug fixed systematically, knowledge gained, pattern identified.
```

---

## 📋 ACTIVATION CHECKLIST

- [ ] **Ponytail Thinking**: Teach Claude structured reasoning
- [ ] **Design Skills**: Embed design system knowledge
- [ ] **Memory System**: Configure Firestore + Obsidian integration
- [ ] **Motion Dev**: GSAP library + animation specs ready
- [ ] **Design Stack**: Component library generated
- [ ] **SEEDANCE 2.0**: Prompt templates loaded
- [ ] **Code Review**: Checklist automated
- [ ] **Obsidian**: Vault initialized, backlinking active
- [ ] **Systematic Workflow**: Task definitions parsed, checkpoint system active
- [ ] **Integration Testing**: All 9 skills working together

---

## 🚀 DEPLOYMENT

```bash
# Activate all Claude enhancements in Antigravity

antigravity_cli configure-claude \
  --enable-ponytail-thinking \
  --enable-design-skills \
  --enable-memory-system \
  --enable-motion-dev \
  --enable-seedance \
  --enable-code-review \
  --enable-obsidian-integration \
  --enable-systematic-workflow \
  --obsidian-vault-path "./research-vault/" \
  --firestore-project "mdr-cholera-app" \
  --deploy
```

---

**END OF CLAUDE ENHANCEMENT SPECIFICATIONS**

This transforms Antigravity's Claude from a general-purpose assistant into a **specialized, multi-skilled drug discovery systems architect**.

Next steps:
1. Implement each skill in Antigravity
2. Connect all systems (Firebase, Obsidian, local tools)
3. Run first end-to-end test
4. Iterate & optimize based on real usage
