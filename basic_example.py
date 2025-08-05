import langextract as lx
import os
import webbrowser
from dotenv import load_dotenv; load_dotenv()

def basic_extraction():
    """Extract entities from a sports news text about Neymar using a healthcare example as guidance."""

    input_text = """Neymar Jr. has returned to Santos FC on a three-year deal starting August 15, 2025, 
    marking an emotional homecoming after his stints in Europe. The contract includes performance bonuses 
    worth up to €15 million. Club director Andrés Sánchez announced the signing at a press conference 
    in São Paulo, Brazil."""

    prompt = "Extract people, organizations, roles, dates, locations, and financial terms in order of appearance. " \
             "Use exact text spans. Do not paraphrase. Avoid overlapping extractions."

    examples = [
        lx.data.ExampleData(
            text="Dr. Maria Lopez, Director of Public Health, launched a polio vaccination campaign on March 15, 2025 "
                 "in São Paulo. The initiative is funded with €20 million from the World Health Organization.",
            extractions=[
                lx.data.Extraction(extraction_class="person", extraction_text="Dr. Maria Lopez"),
                lx.data.Extraction(extraction_class="title", extraction_text="Director of Public Health"),
                lx.data.Extraction(extraction_class="product", extraction_text="polio vaccination campaign"),
                lx.data.Extraction(extraction_class="date", extraction_text="March 15, 2025"),
                lx.data.Extraction(extraction_class="location", extraction_text="São Paulo"),
                lx.data.Extraction(extraction_class="price", extraction_text="€20 million"),
                lx.data.Extraction(extraction_class="company", extraction_text="World Health Organization"),
            ]
        )
    ]

    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError("GOOGLE_API_KEY is not set in environment variables.")

    try:
        print("Running extraction...")
        result = lx.extract(
            text_or_documents=input_text,
            prompt_description=prompt,
            examples=examples,
            api_key=api_key,
            model_id="gemini-2.5-flash"
        )

        print("\nExtracted Entities:")
        print("-" * 60)

        for entity in result.extractions:
            position = ""
            if hasattr(entity, 'char_interval') and entity.char_interval:
                start = entity.char_interval.start_pos
                end = entity.char_interval.end_pos
                position = f" (chars {start}-{end})"
            print(f"{entity.extraction_class.title()}: {entity.extraction_text}{position}")

        # Save result
        output_file = "extraction_results.jsonl"
        lx.io.save_annotated_documents([result], output_name=output_file, output_dir=".")
        print(f"\nResult saved to {output_file}")

        # Generate visualization
        viz_file = "basic_extraction_viz.html"
        html_content = lx.visualize(output_file)
        with open(viz_file, "w", encoding="utf-8") as f:
            f.write(html_content)
        print(f"Visualization saved to: {viz_file}")
        webbrowser.open(f"file://{os.path.abspath(viz_file)}")

    except Exception as e:
        import traceback
        print(f"Error during extraction: {e}")
        print("\nFull traceback:")
        traceback.print_exc()
        print("\nTroubleshooting:")
        print("1. Install langextract: pip install git+https://github.com/google/langextract")
        print("2. Set GOOGLE_API_KEY in environment")
        print("3. Ensure access to Gemini API")
        print("4. Check internet connection")

# Run
if __name__ == "__main__":
    basic_extraction()