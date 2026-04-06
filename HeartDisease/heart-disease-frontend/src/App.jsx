import React, { useState } from "react";
import axios from "axios";
import FileUpload from "./components/FileUpload";
import Results from "./components/Results";
import Visualizations from "./components/Visualizations";

function App() {
  const [results, setResults] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleFileUpload = async (file) => {
    setLoading(true);
    setError(null);

    const formData = new FormData();
    formData.append("file", file);

    try {
      const response = await axios.post(
        "http://localhost:5000/upload",
        formData,
        {
          headers: {
            "Content-Type": "multipart/form-data",
          },
        }
      );
      setResults(response.data);
    } catch (err) {
      setError(err.response?.data?.error || "An error occurred during upload");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      <div className="container mx-auto px-4 py-8">
        <div className="max-w-6xl mx-auto">
          {/* Header */}
          <div className="text-center mb-8">
            <h1 className="text-4xl font-bold text-gray-800 mb-2">
              Heart Disease Prediction System
            </h1>
            <p className="text-gray-600">
              Upload medical report for AI-powered diagnosis
            </p>
          </div>

          {/* Upload Section */}
          <div className="mb-8">
            <FileUpload onUpload={handleFileUpload} loading={loading} />
          </div>

          {/* Error Display */}
          {error && (
            <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded mb-4">
              {error}
            </div>
          )}

          {/* Results Section */}
          {results && (
            <div className="space-y-6">
              <Results data={results} />
              <Visualizations data={results} />
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

export default App;
