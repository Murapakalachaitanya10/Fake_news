import { useState } from "react";

function Translator({ text }) {
  const [fromLanguage] = useState("en");
  const [toLanguage, setToLanguage] = useState("te");

  const [translatedText, setTranslatedText] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  // From language is intentionally fixed to English.
  const fromLanguageName = "English";

  const languages = [
    { code: "te", name: "Telugu" },
    { code: "hi", name: "Hindi" },
    { code: "ta", name: "Tamil" },
    { code: "kn", name: "Kannada" },
    { code: "ml", name: "Malayalam" },
    { code: "mr", name: "Marathi" },
    { code: "bn", name: "Bengali" },
  ];

  const translateText = async () => {
    // Translate a copy of the original article.
    // The translated result is displayed separately and never replaces
    // the original article used for prediction.
    if (!text.trim()) {
      setError("Enter some text first.");
      return;
    }

    try {
      setLoading(true);
      setError("");
      setTranslatedText("");

      const url =
        `https://api.mymemory.translated.net/get` +
        `?q=${encodeURIComponent(text)}` +
        `&langpair=${fromLanguage}|${toLanguage}`;

      const response = await fetch(url);

      if (!response.ok) {
        throw new Error("Translation failed.");
      }

      const data = await response.json();
      const result = data?.responseData?.translatedText;

      if (!result) {
        throw new Error("Translation result not available.");
      }

      setTranslatedText(result);
    } catch (err) {
      setError(err.message || "Unable to translate.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="translator-box">
      <div className="translator-header">
        <h5>🌐 Translator</h5>
        <span>Translate the news into your preferred language</span>
      </div>

      <div className="translator-controls">
        <div className="language-select">
          <label>From</label>
          <select className="form-select" value={fromLanguage} disabled>
            <option value="en">{fromLanguageName}</option>
          </select>
        </div>

        <div className="swap-icon" aria-hidden="true">
          →
        </div>

        <div className="language-select">
          <label>To</label>
          <select
            className="form-select"
            value={toLanguage}
            onChange={(e) => setToLanguage(e.target.value)}
          >
            {languages.map((language) => (
              <option key={language.code} value={language.code}>
                {language.name}
              </option>
            ))}
          </select>
        </div>

        <button
          type="button"
          className="btn btn-info translate-button"
          onClick={translateText}
          disabled={loading}
        >
          {loading ? "Translating..." : "Translate"}
        </button>
      </div>

      {translatedText && (
        <div className="translated-result">
          <div className="translated-title">Translation</div>
          <p>{translatedText}</p>
        </div>
      )}

      {error && <div className="text-danger mt-3">{error}</div>}
    </div>
  );
}

export default Translator;
