export default function LoadingSpinner() {
  return (
    <div className="loading-container" role="status" aria-label="Generating question">
      <div className="spinner">
        <div className="spinner-ring"></div>
        <div className="spinner-ring"></div>
        <div className="spinner-ring"></div>
      </div>
      <p className="loading-text">Generating Question...</p>
    </div>
  );
}
