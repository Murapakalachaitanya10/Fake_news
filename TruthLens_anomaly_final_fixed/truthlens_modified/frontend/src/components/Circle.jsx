function Circle({ percentage, label }) {
  return (
    <div
      className="confidence-circle"
      style={{
        "--percentage": `${percentage}%`,
      }}
    >
      <div className="confidence-inner">
        <strong>{percentage}%</strong>
        <span>{label}</span>
      </div>
    </div>
  );
}

export default Circle;