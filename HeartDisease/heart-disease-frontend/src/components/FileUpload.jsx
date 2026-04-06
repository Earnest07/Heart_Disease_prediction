import React, { useCallback } from "react";
import { Upload, FileText } from "lucide-react";

const FileUpload = ({ onUpload, loading }) => {
  const [dragActive, setDragActive] = React.useState(false);
  const [selectedFile, setSelectedFile] = React.useState(null);

  const handleDrag = useCallback((e) => {
    e.preventDefault();
    e.stopPropagation();
    if (e.type === "dragenter" || e.type === "dragover") {
      setDragActive(true);
    } else if (e.type === "dragleave") {
      setDragActive(false);
    }
  }, []);

  const handleDrop = useCallback((e) => {
    e.preventDefault();
    e.stopPropagation();
    setDragActive(false);

    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      handleFile(e.dataTransfer.files[0]);
    }
  }, []);

  const handleChange = (e) => {
    if (e.target.files && e.target.files[0]) {
      handleFile(e.target.files[0]);
    }
  };

  const handleFile = (file) => {
    setSelectedFile(file);
    onUpload(file);
  };

  return (
    <div className="bg-white rounded-lg shadow-lg p-8">
      <div
        className={`border-2 border-dashed rounded-lg p-12 text-center transition-colors ${
          dragActive
            ? "border-indigo-500 bg-indigo-50"
            : "border-gray-300 hover:border-indigo-400"
        }`}
        onDragEnter={handleDrag}
        onDragLeave={handleDrag}
        onDragOver={handleDrag}
        onDrop={handleDrop}
      >
        <input
          type="file"
          id="file-upload"
          className="hidden"
          accept=".pdf,.txt"
          onChange={handleChange}
          disabled={loading}
        />

        <label htmlFor="file-upload" className="cursor-pointer">
          {loading ? (
            <div className="flex flex-col items-center">
              <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-indigo-600 mb-4"></div>
              <p className="text-gray-600">Processing medical report...</p>
            </div>
          ) : (
            <div className="flex flex-col items-center">
              <Upload className="w-12 h-12 text-indigo-500 mb-4" />
              <p className="text-lg font-medium text-gray-700 mb-2">
                Drop medical report here or click to upload
              </p>
              <p className="text-sm text-gray-500">
                Supports PDF and TXT files
              </p>
              {selectedFile && (
                <div className="mt-4 flex items-center text-green-600">
                  <FileText className="w-5 h-5 mr-2" />
                  <span>{selectedFile.name}</span>
                </div>
              )}
            </div>
          )}
        </label>
      </div>
    </div>
  );
};

export default FileUpload;
