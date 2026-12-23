
import { useState } from "react";
import {
  BrainCircuit,
  LayoutDashboard,
  FileSearch,
  Users,
  Settings,
  Bell,
  Search,
  UploadCloud,
  FileText,
  X,
  Sparkles,
  ArrowRight,
  CheckCircle2,
  AlertCircle,
  LoaderCircle,
  BriefcaseBusiness,
} from "lucide-react";
import "./App.css";

const API_URL = "http://127.0.0.1:8000";

function App() {
  const [file, setFile] = useState(null);
  const [jobTitle, setJobTitle] = useState("Junior AI / Python Developer");
  const [requiredSkills, setRequiredSkills] = useState(
    "Python, SQL, FastAPI, Git, Data Analysis"
  );
  const [preferredSkills, setPreferredSkills] = useState(
    "Machine Learning, React, PostgreSQL, RAG"
  );
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  function handleFile(selectedFile) {
    if (!selectedFile) return;

    const extension = selectedFile.name.split(".").pop().toLowerCase();

    if (!["pdf", "docx"].includes(extension)) {
      setError("Please upload a PDF or DOCX resume.");
      return;
    }

    if (selectedFile.size > 5 * 1024 * 1024) {
      setError("Your resume must be 5 MB or smaller.");
      return;
    }

    setFile(selectedFile);
    setResult(null);
    setError("");
  }

  async function analyzeResume(event) {
    event.preventDefault();
    setError("");
    setResult(null);

    if (!file) {
      setError("Please upload your resume first.");
      return;
    }

    setLoading(true);

    const formData = new FormData();
    formData.append("resume", file);
    formData.append("job_title", jobTitle);
    formData.append("required_skills", requiredSkills);
    formData.append("preferred_skills", preferredSkills);

    try {
      const response = await fetch(`${API_URL}/api/analyze`, {
        method: "POST",
        body: formData,
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Resume analysis failed.");
      }

      setResult(data);
    } catch (err) {
      setError(
        err.message || "Could not connect to the analysis server."
      );
    } finally {
      setLoading(false);
    }
  }

  const score = result?.result?.final_score ?? 0;

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-icon">
            <BrainCircuit size={25} />
          </div>
          <div>
            <h2>TalentIQ</h2>
            <span>RESUME INTELLIGENCE</span>
          </div>
        </div>

        <div className="workspace-label">WORKSPACE</div>

        <nav className="nav-menu">
          <a className="nav-item active" href="#dashboard">
            <LayoutDashboard size={19} />
            Dashboard
          </a>
          <a className="nav-item" href="#analyzer">
            <FileSearch size={19} />
            Resume Analyzer
          </a>
          <a className="nav-item" href="#results">
            <Users size={19} />
            Match Results
          </a>
        </nav>

        <div className="sidebar-bottom">
          <a className="nav-item" href="#settings">
            <Settings size={19} />
            Settings
          </a>
          <div className="sidebar-profile">
            <div className="avatar">TI</div>
            <div>
              <strong>Workspace</strong>
              <span>Personal account</span>
            </div>
          </div>
        </div>
      </aside>

      <main className="main-content" id="dashboard">
        <header className="topbar">
          <div className="breadcrumb">
            Workspace <span>/</span> <strong>Dashboard</strong>
          </div>
          <div className="topbar-right">
            <span className="system-status">
              <span className="status-dot" />
              AI engine ready
            </span>
            <button className="icon-button" aria-label="Notifications">
              <Bell size={19} />
            </button>
            <div className="top-avatar">U</div>
          </div>
        </header>

        <section className="page-heading">
          <div>
            <div className="eyebrow">
              <Sparkles size={15} /> INTELLIGENT RECRUITMENT
            </div>
            <h1>Resume Matching Dashboard</h1>
            <p>
              Analyze resumes against job requirements with transparent,
              skill-based AI matching.
            </p>
          </div>
          <div className="heading-date">
            <span>PROJECT STATUS</span>
            <strong><span className="status-dot" /> Prototype v0.1</strong>
          </div>
        </section>

        <section className="overview-grid">
          <div className="overview-card">
            <div className="overview-icon purple"><FileText size={20} /></div>
            <div>
              <span>Current document</span>
              <strong>{file ? "1 resume uploaded" : "No resume uploaded"}</strong>
              <small>{file ? file.name : "Awaiting upload"}</small>
            </div>
          </div>
          <div className="overview-card">
            <div className="overview-icon blue"><BriefcaseBusiness size={20} /></div>
            <div>
              <span>Target position</span>
              <strong>{jobTitle || "Not specified"}</strong>
              <small>Job requirements</small>
            </div>
          </div>
          <div className="overview-card">
            <div className="overview-icon green"><BrainCircuit size={20} /></div>
            <div>
              <span>Analysis engine</span>
              <strong>Hybrid matching</strong>
              <small>Skills + text similarity</small>
            </div>
          </div>
        </section>

        <section className="analyzer-layout" id="analyzer">
          <form className="panel analysis-panel" onSubmit={analyzeResume}>
            <div className="panel-heading">
              <div>
                <span className="section-kicker">STEP 01</span>
                <h2>Configure your analysis</h2>
                <p>Upload a resume and define the target role.</p>
              </div>
              <div className="heading-icon"><FileSearch size={21} /></div>
            </div>

            <label className="field-label">UPLOAD RESUME</label>
            <label
              className="upload-zone"
              onDragOver={(event) => event.preventDefault()}
              onDrop={(event) => {
                event.preventDefault();
                handleFile(event.dataTransfer.files[0]);
              }}
            >
              <input
                type="file"
                accept=".pdf,.docx"
                onChange={(event) => handleFile(event.target.files[0])}
                hidden
              />
              <div className="upload-icon"><UploadCloud size={25} /></div>
              <strong>{file ? file.name : "Drop your resume here"}</strong>
              <span>
                {file
                  ? `${(file.size / 1024).toFixed(1)} KB · Ready to analyze`
                  : "or click to browse your files"}
              </span>
              <small>PDF or DOCX · Maximum 5 MB</small>
              {file && (
                <button
                  type="button"
                  className="remove-file"
                  onClick={(event) => {
                    event.preventDefault();
                    setFile(null);
                    setResult(null);
                  }}
                  aria-label="Remove uploaded file"
                >
                  <X size={16} />
                </button>
              )}
            </label>

            <div className="field-group">
              <label className="field-label" htmlFor="job-title">
                TARGET JOB TITLE
              </label>
              <input
                id="job-title"
                value={jobTitle}
                onChange={(event) => setJobTitle(event.target.value)}
                placeholder="e.g. Junior Data Scientist"
                required
              />
            </div>

            <div className="field-group">
              <label className="field-label" htmlFor="required">
                REQUIRED SKILLS
                <span className="required-tag">ESSENTIAL</span>
              </label>
              <textarea
                id="required"
                value={requiredSkills}
                onChange={(event) => setRequiredSkills(event.target.value)}
                placeholder="Python, SQL, Machine Learning..."
                rows={3}
                required
              />
              <small>Separate skills with commas.</small>
            </div>

            <div className="field-group">
              <label className="field-label" htmlFor="preferred">
                PREFERRED SKILLS
                <span className="optional-tag">OPTIONAL</span>
              </label>
              <textarea
                id="preferred"
                value={preferredSkills}
                onChange={(event) => setPreferredSkills(event.target.value)}
                placeholder="FastAPI, React, Git..."
                rows={3}
              />
              <small>Additional skills that strengthen a match.</small>
            </div>

            {error && (
              <div className="error-message">
                <AlertCircle size={17} /> {error}
              </div>
            )}

            <button className="analyze-button" type="submit" disabled={loading}>
              {loading ? (
                <><LoaderCircle className="spin" size={19} /> Analyzing resume...</>
              ) : (
                <>Analyze resume <ArrowRight size={19} /></>
              )}
            </button>
            <p className="privacy-note">
              <CheckCircle2 size={14} /> Your file is processed for this
              analysis and is not saved by this prototype.
            </p>
          </form>

          <div className="right-column">
            <section className="panel result-panel" id="results">
              <div className="panel-heading">
                <div>
                  <span className="section-kicker">STEP 02</span>
                  <h2>Match intelligence</h2>
                  <p>Your analysis results appear here.</p>
                </div>
                <div className="heading-icon"><Sparkles size={21} /></div>
              </div>

              {result ? (
                <>
                  <div className="score-area">
                    <div
                      className="score-ring"
                      style={{ "--score": `${score * 3.6}deg` }}
                    >
                      <div className="score-inner">
                        <strong>{score.toFixed(1)}<small>%</small></strong>
                        <span>Match score</span>
                      </div>
                    </div>
                    <div className="score-description">
                      <span className="result-badge">ANALYSIS COMPLETE</span>
                      <h3>Matching estimate</h3>
                      <p>
                        Your resume was evaluated against the selected job
                        requirements.
                      </p>
                    </div>
                  </div>

                  <div className="metric-grid">
                    <div className="metric-box">
                      <span>Skill match</span>
                      <strong>{result.result.skill_score}%</strong>
                    </div>
                    <div className="metric-box">
                      <span>Text similarity</span>
                      <strong>{result.result.text_similarity}%</strong>
                    </div>
                    <div className="metric-box">
                      <span>Skills detected</span>
                      <strong>{result.candidate_skills.length}</strong>
                    </div>
                  </div>

                  <div className="skills-section">
                    <h3><CheckCircle2 size={17} /> Matched required skills</h3>
                    <div className="skill-chips">
                      {result.result.matched_required_skills.length
                        ? result.result.matched_required_skills.map((skill) => (
                            <span className="skill-chip matched" key={skill}>
                              <CheckCircle2 size={13} /> {skill}
                            </span>
                          ))
                        : <span className="empty-text">No required skills matched.</span>}
                    </div>
                  </div>

                  <div className="skills-section">
                    <h3><AlertCircle size={17} /> Missing required skills</h3>
                    <div className="skill-chips">
                      {result.result.missing_required_skills.length
                        ? result.result.missing_required_skills.map((skill) => (
                            <span className="skill-chip missing" key={skill}>{skill}</span>
                          ))
                        : <span className="empty-text">No missing required skills.</span>}
                    </div>
                  </div>

                  <div className="skills-section">
                    <h3><Sparkles size={17} /> Preferred skills matched</h3>
                    <div className="skill-chips">
                      {result.result.matched_preferred_skills.length
                        ? result.result.matched_preferred_skills.map((skill) => (
                            <span className="skill-chip preferred" key={skill}>{skill}</span>
                          ))
                        : <span className="empty-text">No preferred skills matched.</span>}
                    </div>
                  </div>

                  <div className="explanation-box">
                    <strong>Why this score?</strong>
                    {result.result.explanations.map((item, index) => (
                      <p key={index}>• {item}</p>
                    ))}
                  </div>

                  <p className="scoring-disclaimer">{result.scoring_note}</p>
                </>
              ) : (
                <div className="empty-result">
                  <div className="empty-illustration">
                    <BrainCircuit size={38} />
                    <span><Sparkles size={17} /></span>
                  </div>
                  <h3>Ready when you are</h3>
                  <p>
                    Upload a resume and configure a target role. Your
                    explainable matching results will appear here.
                  </p>
                  <div className="empty-checklist">
                    <span><CheckCircle2 size={16} /> Resume text extraction</span>
                    <span><CheckCircle2 size={16} /> Skill-based comparison</span>
                    <span><CheckCircle2 size={16} /> Transparent explanations</span>
                  </div>
                </div>
              )}
            </section>

            <section className="method-card">
              <div className="method-icon"><Sparkles size={19} /></div>
              <div>
                <strong>How matching works</strong>
                <p>
                  A hybrid approach combines skill compatibility (70%) and
                  text similarity (30%). These are prototype heuristics,
                  not validated hiring predictions.
                </p>
              </div>
            </section>
          </div>
        </section>

        <footer className="page-footer">
          <span>TalentIQ · Resume Intelligence</span>
          <span>Built with Python, FastAPI & React</span>
        </footer>
      </main>
    </div>
  );
}

export default App;
