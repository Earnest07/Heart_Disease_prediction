import React from "react";
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  RadarChart,
  PolarGrid,
  PolarAngleAxis,
  PolarRadiusAxis,
  Radar,
  ResponsiveContainer,
  Cell,
} from "recharts";

const Visualizations = ({ data }) => {
  const { normalized_features, feature_stats, feature_names } = data;

  // Prepare comparison data
  const comparisonData = feature_names.map((feature) => ({
    name: feature,
    patient: normalized_features[feature],
    diseased_avg: feature_stats.disease_means[feature],
    healthy_avg: feature_stats.no_disease_means[feature],
  }));

  // Prepare radar chart data
  const radarData = feature_names.slice(0, 8).map((feature) => ({
    feature: feature,
    value: normalized_features[feature],
    fullMark: 3,
  }));

  return (
    <div className="bg-white rounded-lg shadow-lg p-8">
      <h2 className="text-2xl font-bold text-gray-800 mb-6">
        Feature Comparison & Analysis
      </h2>

      {/* Bar Chart Comparison */}
      <div className="mb-8">
        <h3 className="text-lg font-semibold text-gray-700 mb-4">
          Patient vs Average Values
        </h3>
        <ResponsiveContainer width="100%" height={400}>
          <BarChart data={comparisonData}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="name" angle={-45} textAnchor="end" height={100} />
            <YAxis />
            <Tooltip />
            <Legend />
            <Bar dataKey="patient" fill="#4F46E5" name="Patient" />
            <Bar dataKey="diseased_avg" fill="#EF4444" name="Disease Avg" />
            <Bar dataKey="healthy_avg" fill="#10B981" name="Healthy Avg" />
          </BarChart>
        </ResponsiveContainer>
      </div>

      {/* Radar Chart */}
      <div>
        <h3 className="text-lg font-semibold text-gray-700 mb-4">
          Feature Profile (Top 8)
        </h3>
        <ResponsiveContainer width="100%" height={400}>
          <RadarChart data={radarData}>
            <PolarGrid />
            <PolarAngleAxis dataKey="feature" />
            <PolarRadiusAxis angle={90} domain={[-3, 3]} />
            <Radar
              name="Patient Values"
              dataKey="value"
              stroke="#4F46E5"
              fill="#4F46E5"
              fillOpacity={0.6}
            />
            <Tooltip />
          </RadarChart>
        </ResponsiveContainer>
      </div>

      {/* Risk Indicators */}
      <div className="mt-8">
        <h3 className="text-lg font-semibold text-gray-700 mb-4">
          Key Risk Indicators
        </h3>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {comparisonData.slice(0, 6).map((item, idx) => {
            const deviation = item.patient - item.healthy_avg;
            const isRisk = Math.abs(deviation) > 1;

            return (
              <div
                key={idx}
                className={`p-4 rounded-lg border-2 ${
                  isRisk
                    ? "bg-orange-50 border-orange-300"
                    : "bg-green-50 border-green-300"
                }`}
              >
                <p className="font-semibold text-gray-800">{item.name}</p>
                <p className="text-sm text-gray-600 mt-1">
                  Patient: {item.patient.toFixed(2)} | Healthy Avg:{" "}
                  {item.healthy_avg.toFixed(2)}
                </p>
                <div className="mt-2">
                  <div className="w-full bg-gray-200 rounded-full h-2">
                    <div
                      className={`h-2 rounded-full ${
                        isRisk ? "bg-orange-500" : "bg-green-500"
                      }`}
                      style={{
                        width: `${Math.min(Math.abs(deviation) * 20, 100)}%`,
                      }}
                    ></div>
                  </div>
                </div>
              </div>
            );
          })}
        </div>
      </div>
    </div>
  );
};

export default Visualizations;