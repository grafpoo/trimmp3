class Trimmer:
    def __init__(self, input_file, output_file, start_time, end_time):
        self.input_file = input_file
        self.output_file = output_file
        self.start_time = start_time
        self.end_time = end_time

    def trim(self):
        from pydub import AudioSegment

        audio = AudioSegment.from_file(self.input_file)
        start_ms = self.start_time * 1000
        end_ms = self.end_time * 1000
        trimmed_audio = audio[start_ms:end_ms]
        trimmed_audio.export(self.output_file, format="mp3")

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Trim an MP3 file.")
    parser.add_argument("input_file", help="Path to the input MP3 file.")
    parser.add_argument("output_file", help="Path to the output MP3 file.")
    parser.add_argument("start_time", type=float, help="Start time in seconds.")
    parser.add_argument("end_time", type=float, help="End time in seconds.")
    args = parser.parse_args()

    trimmer = Trimmer(args.input_file, args.output_file, args.start_time, args.end_time)
    trimmer.trim()