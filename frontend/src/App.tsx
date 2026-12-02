import { useEffect, useRef, useState } from "react";

type HealthStatus = "checking" | "online" | "offline";
type ReviewFinding = {
  severity?: string;
  category?: string;
  file?: string;
  line?: number;
  title?: string;
  description?: string;
  suggestion?: string;
};
type ReviewResult = {
  repository: string;
  pull_request_number: number;
  pull_request_title: string;
  overall_status: string;
  total_files_reviewed: number;
  total_issues_found: number;
  issues: ReviewFinding[];
};
type IconProps = { children: React.ReactNode; className?: string };

function Icon({ children, className }: IconProps) {
  return (
    <svg
      aria-hidden="true"
      className={className}
      fill="none"
      stroke="currentColor"
      strokeLinecap="round"
      strokeLinejoin="round"
      strokeWidth="1.7"
      viewBox="0 0 24 24"
    >
      {children}
    </svg>
  );
}

function App() {
  const [health, setHealth] = useState<HealthStatus>("checking");
  const [owner, setOwner] = useState("");
  const [repo, setRepo] = useState("");
  const [prNumber, setPrNumber] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [review, setReview] = useState<ReviewResult | null>(null);
  const resultsRef = useRef<HTMLElement>(null);

  useEffect(() => {
    const controller = new AbortController();
    fetch("/health", { signal: controller.signal })
      .then((response) => {
        if (!response.ok) throw new Error("Health check failed");
        return response.json();
      })
      .then(() => setHealth("online"))
      .catch((cause: unknown) => {
        if (cause instanceof DOMException && cause.name === "AbortError") return;
        setHealth("offline");
      });

    return () => controller.abort();
  }, []);

  async function submitReview(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setLoading(true);
    setError("");
    setReview(null);

    try {
      const response = await fetch("/review", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          owner: owner.trim(),
          repo: repo.trim(),
          pr_number: Number(prNumber),
        }),
      });
      const data = await response.json();
      if (!response.ok) {
        const detail =
          typeof data.detail === "string" ? data.detail : "Review request failed.";
        throw new Error(detail);
      }

      setReview(data as ReviewResult);
      window.setTimeout(
        () => resultsRef.current?.scrollIntoView({ behavior: "smooth" }),
        80,
      );
    } catch (cause) {
      setError(
        cause instanceof Error
          ? cause.message
          : "Could not complete the review. Please try again.",
      );
    } finally {
      setLoading(false);
    }
  }

  const statusLabel =
    health === "online"
      ? "API connected"
      : health === "checking"
        ? "Checking API"
        : "API unavailable";

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <a className="brand" href="#overview" aria-label="Reviewdesk home">
          <span className="brand-symbol">
            <Icon>
              <path d="m5 12 4 4L19 6" />
              <path d="M20 12v6a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h9" />
            </Icon>
          </span>
          <span className="brand-name">review<span>desk</span></span>
        </a>

        <div className="workspace-label">WORKSPACE</div>
        <nav className="navigation" aria-label="Main navigation">
          <a className="nav-link active" href="#overview">
            <Icon><rect x="3" y="3" width="7" height="7" rx="1" /><rect x="14" y="3" width="7" height="7" rx="1" /><rect x="14" y="14" width="7" height="7" rx="1" /><rect x="3" y="14" width="7" height="7" rx="1" /></Icon>
            Overview
          </a>
          <a className="nav-link" href="#new-review">
            <Icon><path d="M12 5v14M5 12h14" /></Icon>
            New review
          </a>
          <a className="nav-link" href="#review-results">
            <Icon><path d="M8 6h13M8 12h13M8 18h13" /><path d="M3 6h.01M3 12h.01M3 18h.01" /></Icon>
            Review results
          </a>
        </nav>

        <div className="sidebar-bottom">
          <div className={`connection-card ${health}`}>
            <span className="connection-dot" />
            <div>
              <strong>{statusLabel}</strong>
              <span>{health === "online" ? "Ready for a pull request" : "Local service status"}</span>
            </div>
          </div>
          <div className="sidebar-foot">AI code review <span>·</span> v1.0</div>
        </div>
      </aside>

      <main className="main-content" id="overview">
        <header className="topbar">
          <div className="breadcrumb"><span>Workspace</span><span className="crumb-slash">/</span><strong>Overview</strong></div>
          <div className="topbar-right">
            <span className={`api-pill ${health}`}>
              <span className="connection-dot" />
              {statusLabel}
            </span>
            <div className="avatar" aria-label="Local workspace">R</div>
          </div>
        </header>

        <div className="page-content">
          <section className="welcome-row">
            <div>
              <div className="eyebrow"><span className="eyebrow-line" /> YOUR CODE, REVIEWED</div>
              <h1>Good code deserves<br className="mobile-break" /> a <span>second set of eyes.</span></h1>
              <p className="welcome-copy">
                Review a GitHub pull request for bugs, security risks, and code quality issues.
              </p>
            </div>
            <a className="github-link" href="https://github.com" target="_blank" rel="noreferrer">
              <Icon><path d="M9 19c-4.3 1.4-4.3-2.5-6-3m12 6v-3.9a3.4 3.4 0 0 0-.9-2.7c3-.3 6.1-1.5 6.1-6.7a5.2 5.2 0 0 0-1.4-3.6 4.8 4.8 0 0 0-.1-3.6s-1.2-.4-3.9 1.4a13.5 13.5 0 0 0-7.1 0C5 1.1 3.8 1.5 3.8 1.5a4.8 4.8 0 0 0-.1 3.6 5.2 5.2 0 0 0-1.4 3.6c0 5.2 3.1 6.4 6.1 6.7a3.4 3.4 0 0 0-.9 2.7V22" /></Icon>
              GitHub
              <Icon className="external-icon"><path d="M14 3h7v7M10 14 21 3" /><path d="M19 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2h6" /></Icon>
            </a>
          </section>

          <section className="metrics-grid" aria-label="Review status">
            <article className="metric-card">
              <div className="metric-top">
                <span className="metric-label">SERVICE STATUS</span>
                <span className={`metric-icon ${health}`}>
                  <Icon><path d="M12 22s8-4 8-11V5l-8-3-8 3v6c0 7 8 11 8 11Z" /><path d="m9 12 2 2 4-4" /></Icon>
                </span>
              </div>
              <div className={`metric-value status-value ${health}`}>
                {health === "online" ? "Connected" : health === "checking" ? "Checking…" : "Offline"}
              </div>
              <div className="metric-foot"><span className="metric-live-dot" /> FastAPI health endpoint</div>
            </article>
            <article className="metric-card">
              <div className="metric-top">
                <span className="metric-label">FILES REVIEWED</span>
                <span className="metric-icon purple">
                  <Icon><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8Z" /><path d="M14 2v6h6M8 13h8M8 17h8" /></Icon>
                </span>
              </div>
              <div className="metric-value">{review ? review.total_files_reviewed : "—"}</div>
              <div className="metric-foot">{review ? `Latest: ${review.repository} #${review.pull_request_number}` : "Updates after your first review"}</div>
            </article>
            <article className="metric-card">
              <div className="metric-top">
                <span className="metric-label">FINDINGS</span>
                <span className="metric-icon cyan">
                  <Icon><path d="M12 9v4M12 17h.01" /><path d="M10.3 3.9 2.2 18a2 2 0 0 0 1.7 3h16.2a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0Z" /></Icon>
                </span>
              </div>
              <div className="metric-value">{review ? review.total_issues_found : "—"}</div>
              <div className="metric-foot">{review ? "From the latest pull request" : "No review data yet"}</div>
            </article>
          </section>

          <section className="content-grid">
            <article className="panel review-panel" id="new-review">
              <div className="panel-heading">
                <div>
                  <div className="panel-kicker">GET STARTED</div>
                  <h2>Review a pull request</h2>
                  <p>Enter a public or accessible GitHub pull request.</p>
                </div>
                <div className="panel-heading-icon">
                  <Icon><path d="m8 3-5 9 5 9M16 3l5 9-5 9M14 2l-4 20" /></Icon>
                </div>
              </div>

              <form className="review-form" onSubmit={submitReview}>
                <div className="field-row">
                  <label className="form-field">
                    <span>OWNER</span>
                    <input
                      autoComplete="off"
                      onChange={(event) => setOwner(event.target.value)}
                      placeholder="e.g. facebook"
                      required
                      value={owner}
                    />
                  </label>
                  <label className="form-field">
                    <span>REPOSITORY</span>
                    <input
                      autoComplete="off"
                      onChange={(event) => setRepo(event.target.value)}
                      placeholder="e.g. react"
                      required
                      value={repo}
                    />
                  </label>
                </div>
                <label className="form-field pr-field">
                  <span>PULL REQUEST NUMBER</span>
                  <div className="number-input-wrap">
                    <span>#</span>
                    <input
                      min="1"
                      onChange={(event) => setPrNumber(event.target.value)}
                      placeholder="123"
                      required
                      type="number"
                      value={prNumber}
                    />
                  </div>
                </label>

                {error && (
                  <div className="error-message" role="alert">
                    <Icon><circle cx="12" cy="12" r="10" /><path d="M12 8v4M12 16h.01" /></Icon>
                    <span>{error}</span>
                  </div>
                )}

                <button className="submit-button" disabled={loading || health === "offline"} type="submit">
                  {loading ? (
                    <><span className="spinner" /> Reviewing changes…</>
                  ) : (
                    <>Start code review <Icon><path d="M5 12h14M13 6l6 6-6 6" /></Icon></>
                  )}
                </button>
                <div className="form-note">
                  <Icon><rect x="3" y="11" width="18" height="11" rx="2" /><path d="M7 11V7a5 5 0 0 1 10 0v4" /></Icon>
                  Your GitHub token stays on the backend
                </div>
              </form>
            </article>

            <article className="panel activity-panel">
              <div className="panel-heading compact">
                <div>
                  <div className="panel-kicker">HOW IT WORKS</div>
                  <h2>From diff to insight</h2>
                </div>
                <span className="steps-count">01 — 03</span>
              </div>
              <div className="workflow">
                <div className="workflow-step">
                  <span className="step-number">01</span>
                  <span className="step-icon"><Icon><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8Z" /><path d="M14 2v6h6M8 13h8M8 17h5" /></Icon></span>
                  <div><strong>Fetch the changes</strong><p>Pull request files and patches are fetched from GitHub.</p></div>
                </div>
                <div className="workflow-connector" />
                <div className="workflow-step">
                  <span className="step-number">02</span>
                  <span className="step-icon purple"><Icon><path d="M12 3v3M5.6 5.6l2.1 2.1M3 12h3M5.6 18.4l2.1-2.1M12 18v3M18.4 18.4l-2.1-2.1M18 12h3M18.4 5.6l-2.1 2.1" /><circle cx="12" cy="12" r="4" /></Icon></span>
                  <div><strong>Analyze with AI</strong><p>Ollama reviews each available code patch for issues.</p></div>
                </div>
                <div className="workflow-connector" />
                <div className="workflow-step">
                  <span className="step-number">03</span>
                  <span className="step-icon green"><Icon><path d="m5 12 4 4L19 6" /></Icon></span>
                  <div><strong>Review the findings</strong><p>See actionable findings and suggested fixes below.</p></div>
                </div>
              </div>
              <div className="activity-note">
                <span className="note-spark">✦</span>
                <span>Reviews are generated on demand. No sample PRs or demo statistics are shown.</span>
              </div>
            </article>
          </section>

          <section className="panel results-panel" id="review-results" ref={resultsRef}>
            <div className="results-header">
              <div>
                <div className="panel-kicker">LATEST RUN</div>
                <h2>Review results</h2>
              </div>
              {review && (
                <span className={`result-status ${review.overall_status === "approved" ? "approved" : "changes"}`}>
                  <span />                   {review.overall_status.replace(/_/g, " ")}
                </span>
              )}
            </div>

            {!review ? (
              <div className="empty-results">
                <div className="empty-icon">
                  <Icon><path d="M8 6h13M8 12h13M8 18h13" /><path d="M3 6h.01M3 12h.01M3 18h.01" /></Icon>
                </div>
                <strong>Your review findings will show up here</strong>
                <span>Run a review to see the summary, affected files, and AI findings.</span>
                <a href="#new-review">Start your first review <span>→</span></a>
              </div>
            ) : (
              <div className="review-output">
                <div className="review-summary">
                  <div className="summary-pr-icon">
                    <Icon><path d="M6 3v12M18 9a3 3 0 1 0 0-6 3 3 0 0 0 0 6ZM6 21a3 3 0 1 0 0-6 3 3 0 0 0 0 6ZM18 21v-6a6 6 0 0 0-6-6H9" /></Icon>
                  </div>
                  <div className="summary-copy">
                    <strong>{review.pull_request_title || `Pull request #${review.pull_request_number}`}</strong>
                    <span>{review.repository} <span className="summary-separator">·</span> #{review.pull_request_number}</span>
                  </div>
                  <div className="summary-counts">
                    <span><strong>{review.total_files_reviewed}</strong> files</span>
                    <span><strong>{review.total_issues_found}</strong> findings</span>
                  </div>
                </div>
                {review.issues.length ? (
                  <div className="findings-list">
                    {review.issues.map((finding, index) => (
                      <article className="finding-card" key={`${finding.file}-${finding.line}-${index}`}>
                        <div className="finding-meta">
                          <span className={`severity-badge ${normalizeSeverity(finding.severity)}`}>
                            {finding.severity || "Finding"}
                          </span>
                          {finding.category && <span className="category-label">{finding.category}</span>}
                          {finding.file && (
                            <span className="finding-location">
                              {finding.file}{finding.line ? `:${finding.line}` : ""}
                            </span>
                          )}
                        </div>
                        <h3>{finding.title || "Review finding"}</h3>
                        {finding.description && <p>{finding.description}</p>}
                        {finding.suggestion && (
                          <div className="suggestion"><strong>Suggested fix</strong><span>{finding.suggestion}</span></div>
                        )}
                      </article>
                    ))}
                  </div>
                ) : (
                  <div className="no-findings">
                    <span className="success-check"><Icon><path d="m5 12 4 4L19 6" /></Icon></span>
                    <div><strong>No findings returned</strong><span>The reviewer did not identify issues in the available patches.</span></div>
                  </div>
                )}
              </div>
            )}
          </section>

          <footer className="page-footer">
            <span>Built for thoughtful code reviews.</span>
            <span>AI-powered <span className="footer-dot">·</span> Human-reviewed</span>
          </footer>
        </div>
      </main>
    </div>
  );
}

function normalizeSeverity(severity?: string) {
  return severity?.toLowerCase() || "low";
}

export default App;
