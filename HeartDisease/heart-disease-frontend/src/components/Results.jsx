import React from "react";
import { Heart, AlertCircle, CheckCircle, TrendingUp } from "lucide-react";

const Results = ({ data }) => {
  const { diagnosis, prediction, risk_score, confidence, extracted_features } =
    data;

  const isDiseased = prediction === 1;
  const riskPercentage = (risk_score * 100).toFixed(1);
  const confidencePercentage = (confidence * 100).toFixed(1);

  return (
    <div className="bg-white rounded-lg shadow-lg p-8">
      {/* Diagnosis Header */}
      <div
        className={`flex items-center justify-center p-6 rounded-lg mb-6 ${
          isDiseased
            ? "bg-red-50 border-2 border-red-200"
            : "bg-green-50 border-2 border-green-200"
        }`}
      >
        {isDiseased ? (
          <AlertCircle className="w-12 h-12 text-red-500 mr-4" />
        ) : (
          <CheckCircle className="w-12 h-12 text-green-500 mr-4" />
        )}
        <div>
          <h2 className="text-3xl font-bold text-gray-800">{diagnosis}</h2>
          <p className="text-gray-600 mt-1">
            Confidence: {confidencePercentage}%
          </p>
        </div>
      </div>

      {/* Risk Score */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-6">
        <div className="bg-gradient-to-r from-orange-50 to-red-50 p-6 rounded-lg border border-orange-200">
          <div className="flex items-center mb-2">
            <TrendingUp className="w-6 h-6 text-orange-600 mr-2" />
            <h3 className="text-lg font-semibold text-gray-800">Risk Score</h3>
          </div>
          <p className="text-4xl font-bold text-orange-600">
            {riskPercentage}%
          </p>
          <p className="text-sm text-gray-600 mt-2">
            Probability of heart disease
          </p>
        </div>

        <div className="bg-gradient-to-r from-blue-50 to-indigo-50 p-6 rounded-lg border border-blue-200">
          <div className="flex items-center mb-2">
            <Heart className="w-6 h-6 text-blue-600 mr-2" />
            <h3 className="text-lg font-semibold text-gray-800">Prediction</h3>
          </div>
          <p className="text-2xl font-bold text-blue-600">
            {isDiseased ? "Positive" : "Negative"}
          </p>
          <p className="text-sm text-gray-600 mt-2">Classification result</p>
        </div>
      </div>

      {/* Extracted Features */}
      <div className="mt-6">
        <h3 className="text-xl font-semibold text-gray-800 mb-4">
          Extracted Features from Report
        </h3>
        <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-4">
          {Object.entries(extracted_features).map(([key, value]) => (
            <div
              key={key}
              className="bg-gray-50 p-4 rounded-lg border border-gray-200"
            >
              <p className="text-sm text-gray-600 font-medium uppercase">
                {key}
              </p>
              <p className="text-lg font-bold text-gray-800 mt-1">{value}</p>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};

export default Results;
