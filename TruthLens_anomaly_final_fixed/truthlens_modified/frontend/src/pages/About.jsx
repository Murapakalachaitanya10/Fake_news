function About() {
  return (
    <div className="about-page">
      <div className="container">

        {/* Hero */}
        <div className="about-hero text-center">
          <div className="about-badge">
            ABOUT TRUTHLENS
          </div>

          <h1>
            Making News <span>Smarter & Safer</span>
          </h1>

          <p>
            TruthLens is an AI-powered fake news detection system
            designed to help users analyze news content and identify
            potentially misleading information.
          </p>
        </div>


        {/* What is TruthLens */}
        <div className="about-card">

          <h2>
            What is TruthLens?
          </h2>

          <p>
            TruthLens analyzes the text of a news article and predicts
            whether it is likely to be <strong>REAL</strong>,
            <strong> FAKE</strong>, or <strong>UNCERTAIN</strong>.
            The system combines Natural Language Processing,
            Machine Learning, and a fact database to provide a
            prediction along with a confidence score and explanation.
          </p>

        </div>


        {/* How it works */}
        <div className="about-card">

          <h2>
            How It Works
          </h2>

          <div className="row g-4 mt-2">

            <div className="col-md-4">
              <div className="feature-card">
                <div className="feature-number">01</div>

                <h4>Enter News</h4>

                <p>
                  Paste a news article or claim into the TruthLens
                  text box.
                </p>
              </div>
            </div>


            <div className="col-md-4">
              <div className="feature-card">
                <div className="feature-number">02</div>

                <h4>Analyze Text</h4>

                <p>
                  The backend cleans the text and converts it into
                  numerical features using TF-IDF.
                </p>
              </div>
            </div>


            <div className="col-md-4">
              <div className="feature-card">
                <div className="feature-number">03</div>

                <h4>Get Prediction</h4>

                <p>
                  The machine-learning model predicts the result and
                  provides a confidence score and explanation.
                </p>
              </div>
            </div>

          </div>

        </div>


        {/* Technology */}
        <div className="about-card">

          <h2>
            Technology Stack
          </h2>

          <div className="tech-grid">

            <div className="tech-item">
              <strong>React</strong>
              <span>Frontend UI</span>
            </div>

            <div className="tech-item">
              <strong>Bootstrap</strong>
              <span>Responsive Design</span>
            </div>

            <div className="tech-item">
              <strong>Python</strong>
              <span>Machine Learning</span>
            </div>

            <div className="tech-item">
              <strong>Flask</strong>
              <span>Backend API</span>
            </div>

            <div className="tech-item">
              <strong>TF-IDF</strong>
              <span>Text Feature Extraction</span>
            </div>

            <div className="tech-item">
              <strong>Logistic Regression</strong>
              <span>Classification Model</span>
            </div>

          </div>

        </div>


        {/* Features */}
        <div className="about-card">

          <h2>
            Key Features
          </h2>

          <div className="row g-3 mt-2">

            <div className="col-md-6">
              <div className="feature-list">
                ✓ Real-time news analysis
              </div>
            </div>

            <div className="col-md-6">
              <div className="feature-list">
                ✓ REAL / FAKE classification
              </div>
            </div>

            <div className="col-md-6">
              <div className="feature-list">
                ✓ Confidence score
              </div>
            </div>

            <div className="col-md-6">
              <div className="feature-list">
                ✓ Fact database verification
              </div>
            </div>

            <div className="col-md-6">
              <div className="feature-list">
                ✓ Explanation for predictions
              </div>
            </div>

            <div className="col-md-6">
              <div className="feature-list">
                ✓ Responsive React interface
              </div>
            </div>

          </div>

        </div>


        {/* Disclaimer */}
        <div className="about-disclaimer">

          <h4>
            Important
          </h4>

          <p>
            TruthLens is an educational machine-learning project.
            Its predictions should be treated as an additional
            source of information rather than absolute proof that
            a news article is true or false. Always verify important
            claims using reliable and authoritative sources.
          </p>

        </div>

      </div>
    </div>
  );
}

export default About;