import { useState } from "react";
import { predictNews } from "../api.js";
import Translator from "../components/Translator.jsx";
import Circle from "../components/Circle.jsx";
function Home() {

  const [text, setText] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handlePredict = async () => {

    if (!text.trim()) {
      return;
    }

    try {

      setLoading(true);

      const data = await predictNews(text);
      console.log("API response:",data);
      setResult(data);

    } catch (error) {

      console.error(error);
      alert(error.message);

    } finally {

      setLoading(false);

    }
  };
   const fakePercentage = result
  ? result.prediction === "FAKE"
    ? Number(result.confidence.toFixed(2))
    : result.prediction === "REAL"
    ? Number((100 - result.confidence).toFixed(2))
    : 50
  : 0;

const realPercentage = result
  ? result.prediction === "REAL"
    ? Number(result.confidence.toFixed(2))
    : result.prediction === "FAKE"
    ? Number((100 - result.confidence).toFixed(2))
    : 50
  : 0;

  return (
    <div className="container py-5 mt-5">

      <div className="text-center mb-5">

        <div className="chip mb-3">
          AI Powered News Verification
        </div>

        <h1 className="display-4 title">
          Detect{" "}
          <span className="title-portion">
            Fake News
          </span>
        </h1>

        <p className="title-below">
          Analyze news articles using Machine Learning
          and NLP.
        </p>

      </div>

      <div className="tl-card p-4">

        <label className="form-label fw-bold">
          Enter News Article
        </label>

        <textarea
          className="form-control article-textarea"
          rows="10"
          maxLength={5000}
          value={text}
          onChange={(e) => setText(e.target.value)}
          placeholder="Paste your news article here..."
        />

        <div className="text-end mt-2 tl-muted character-count">
          {text.length} / 5000 characters
        </div>
         {/* for translation */}
        <Translator text={text} />

        <button
          className="btn home-btn mt-3"
          onClick={handlePredict}
          disabled={loading}
        >
          {loading ? "Analyzing..." : "Check News"}
        </button>

      </div>

      {result && (

        

        //  adding classname for result color
      <div className={`tl-card p-4 mt-4 ${
        result.prediction === "FAKE"
        ? "result-fake"
        : result.prediction === "REAL"
        ? "result-real"
        : "result-uncertain"
      }`}>

          <h3>
            Prediction:{" "}

            <span className="prediction-text">
              {result.prediction}
            </span>
            
          </h3>
          <p className="tl-muted">
            Model Confidence: {result.confidence}%
          </p>
          <p>
            Fake Probability: {fakePercentage}%
          </p>
          <p>
            Real Probability: {realPercentage}%
          </p>


        </div>

      )}

      {result && (
        <div className={`tl-card p-4 mt-4 anomaly-card ${
          result.anomaly_status === "ANOMALOUS"
            ? "anomaly-high"
            : "anomaly-normal"
        }`}>
          <h3>Anomaly Prediction</h3>
          <div className="anomaly-details">
            <div>
              <span className="tl-muted">Status</span>
              <strong className="anomaly-status">
                {result.anomaly_status || "NORMAL"}
              </strong>
            </div>
            <div>
              <span className="tl-muted">Anomaly Score</span>
              <strong>{Number(result.anomaly_score ?? 0).toFixed(2)}%</strong>
            </div>
          </div>
        </div>
      )}

      {result && (
        <div className="tl-card mobile-card p-4 mt-4 d-flex gap-5 justify-content-around ">
          <Circle
         percentage={result.confidence}
        label="Model Confidence"
        />

       <Circle
        percentage={fakePercentage}
       label="Fake Probability"
       />

      <Circle
       percentage={realPercentage}
       label="Real Probability"
      />

     </div>
      )}

    </div>
  );
}

export default Home;